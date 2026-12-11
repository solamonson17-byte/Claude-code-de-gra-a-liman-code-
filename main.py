import json
import threading
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

APP_NAME = "Liman AI Code"
CONFIG_PATH = Path.home() / ".liman_ai_code" / "providers.json"
DEFAULT_PROVIDERS = [
    {"name": "Qwen Coder (principal)", "base_url": "http://localhost:11434/v1", "model": "qwen2.5-coder:1.5b", "enabled": True},
    {"name": "DeepSeek Coder (revisor)", "base_url": "http://localhost:11434/v1", "model": "deepseek-coder:1.3b", "enabled": False},
    {"name": "CodeGemma 2B (opcional)", "base_url": "http://localhost:11434/v1", "model": "codegemma:2b", "enabled": False},
    {"name": "StarCoder2 3B (opcional)", "base_url": "http://localhost:11434/v1", "model": "starcoder2:3b", "enabled": False},
]

class LimanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Liman AI Code — Windows")
        self.root.geometry("1100x760")
        self.root.minsize(850, 600)
        self.root.configure(bg="#101018")
        self.providers = self.load_config()
        self.busy = False
        self.build_ui()

    def load_config(self):
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        if CONFIG_PATH.exists():
            try:
                data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    old_names = {"Gemini", "Groq", "OpenRouter"}
                    if any(p.get("name") in old_names for p in data if isinstance(p, dict)):
                        return [p.copy() for p in DEFAULT_PROVIDERS]
                    # Corrige nomes antigos e deixa desativados modelos ainda não baixados.
                    merged = [p.copy() for p in data if isinstance(p, dict)]
                    for item in merged:
                        if item.get("model") == "qwen2.5-coder:1.5b-instruct":
                            item["model"] = "qwen2.5-coder:1.5b"
                        if item.get("model") == "deepseek-coder:1.3b":
                            item["enabled"] = False
                    known_models = {p.get("model") for p in merged}
                    for default in DEFAULT_PROVIDERS:
                        if default["model"] not in known_models:
                            merged.append(default.copy())
                    return merged
            except Exception:
                pass
        return DEFAULT_PROVIDERS.copy()

    def save_config(self):
        safe = [{k: p.get(k) for k in ("name", "base_url", "model", "enabled")} for p in self.providers]
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        CONFIG_PATH.write_text(json.dumps(safe, ensure_ascii=False, indent=2), encoding="utf-8")

    def build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#101018", borderwidth=0)
        style.configure("TNotebook.Tab", background="#242238", foreground="white", padding=(14, 8))
        style.map("TNotebook.Tab", background=[("selected", "#713bd1")])
        style.configure("TButton", background="#713bd1", foreground="white", padding=8)
        style.map("TButton", background=[("active", "#8955ed")])

        header = tk.Frame(self.root, bg="#171321", padx=22, pady=16)
        header.pack(fill="x")
        tk.Label(header, text="LIMAN AI CODE", bg="#171321", fg="#c7a6ff",
                 font=("Segoe UI", 20, "bold")).pack(side="left")
        tk.Label(header, text="  •  MULTI-AI CODING WORKSPACE", bg="#171321", fg="#aaa2b8",
                 font=("Segoe UI", 9)).pack(side="left", pady=(7, 0))
        self.status = tk.Label(header, text="Pronto", bg="#171321", fg="#a8e6b0",
                               font=("Segoe UI", 10))
        self.status.pack(side="right")

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=18, pady=18)
        self.work_tab = tk.Frame(self.tabs, bg="#101018")
        self.settings_tab = tk.Frame(self.tabs, bg="#101018")
        self.tabs.add(self.work_tab, text="  Projeto  ")
        self.tabs.add(self.settings_tab, text="  Provedores de IA  ")
        self.build_work_tab()
        self.build_settings_tab()

    def build_work_tab(self):
        tk.Label(self.work_tab, text="O que vamos construir?", bg="#101018", fg="white",
                 font=("Segoe UI", 16, "bold")).pack(anchor="w", pady=(8, 6))
        self.prompt = tk.Text(self.work_tab, height=6, bg="#1b1a27", fg="white",
                              insertbackground="white", relief="flat", wrap="word",
                              font=("Segoe UI", 11), padx=12, pady=10)
        self.prompt.pack(fill="x", pady=(0, 12))
        self.prompt.insert("1.0", "Descreva seu projeto, o que ele deve fazer e qual linguagem deseja usar...")
        controls = tk.Frame(self.work_tab, bg="#101018")
        controls.pack(fill="x", pady=(0, 12))
        self.start_btn = ttk.Button(controls, text="Começar projeto", command=self.start_project)
        self.start_btn.pack(side="left")
        ttk.Button(controls, text="Limpar resultado", command=self.clear_output).pack(side="left", padx=8)
        self.output = tk.Text(self.work_tab, bg="#171722", fg="#e9e4f2", insertbackground="white",
                              relief="flat", wrap="word", font=("Consolas", 10), padx=12, pady=12)
        self.output.pack(fill="both", expand=True)
        self.output.insert("1.0", "O resultado das IAs aparecerá aqui.\n\nConfigure pelo menos um provedor na aba 'Provedores de IA'.")
        self.output.configure(state="disabled")

    def build_settings_tab(self):
        tk.Label(self.settings_tab, text="Conecte suas IAs", bg="#101018", fg="white",
                 font=("Segoe UI", 16, "bold")).pack(anchor="w", pady=(8, 4))
        tk.Label(self.settings_tab,
                 text="Modelos locais gratuitos pelo Ollama. Não precisam de chave API. Ative apenas os modelos que você já baixou. Com 8 GB de RAM, mantenha poucos modelos ativos.",
                 bg="#101018", fg="#aaa2b8", wraplength=900, justify="left").pack(anchor="w", pady=(0, 8))
        tk.Label(self.settings_tab,
                 text="CATÁLOGO DE SERVIÇOS ONLINE\nChatGPT, Gemini e Claude: as versões gratuitas dos sites não fornecem, por si só, uma API gratuita para este aplicativo. Por isso, não aparecem como provedores automáticos. O Liman usa modelos locais nesta versão.",
                 bg="#211b30", fg="#e4d8f5", wraplength=900, justify="left",
                 padx=12, pady=10).pack(anchor="w", fill="x", pady=(0, 12))
        self.provider_rows = []
        for index, provider in enumerate(self.providers):
            card = tk.Frame(self.settings_tab, bg="#1b1a27", padx=12, pady=10)
            card.pack(fill="x", pady=5)
            enabled = tk.BooleanVar(value=provider.get("enabled", False))
            tk.Checkbutton(card, text="Ativar", variable=enabled, bg="#1b1a27", fg="white",
                           selectcolor="#713bd1", activebackground="#1b1a27").grid(row=0, column=0, sticky="w")
            entries = {}
            for col, (key, label, width) in enumerate([
                ("name", "Nome", 15), ("base_url", "URL da API", 42), ("model", "Modelo", 28)
            ], start=1):
                tk.Label(card, text=label, bg="#1b1a27", fg="#c7a6ff").grid(row=0, column=col, sticky="w", padx=5)
                entry = tk.Entry(card, width=width, bg="#292638", fg="white", insertbackground="white", relief="flat")
                entry.insert(0, provider.get(key, ""))
                entry.grid(row=1, column=col, padx=5, pady=(4, 0), sticky="ew")
                entries[key] = entry
            card.grid_columnconfigure(2, weight=2)
            card.grid_columnconfigure(3, weight=1)
            self.provider_rows.append((enabled, entries))

        bottom = tk.Frame(self.settings_tab, bg="#101018")
        bottom.pack(fill="x", pady=12)
        ttk.Button(bottom, text="Salvar provedores", command=self.save_providers).pack(side="left")
        ttk.Button(bottom, text="Adicionar provedor", command=self.add_provider).pack(side="left", padx=8)

    def add_provider(self):
        self.providers.append({"name": "Novo modelo local", "base_url": "http://localhost:11434/v1",
                               "model": "nome-do-modelo", "enabled": False})
        for child in self.settings_tab.winfo_children():
            child.destroy()
        self.build_settings_tab()

    def save_providers(self):
        updated = []
        for enabled, entries in self.provider_rows:
            item = {key: entry.get().strip() for key, entry in entries.items()}
            item["enabled"] = enabled.get()
            updated.append(item)
        self.providers = updated
        self.save_config()
        self.status.config(text="Provedores salvos", fg="#a8e6b0")
        messagebox.showinfo("Salvo", "Modelos locais salvos. Nenhuma chave API é necessária.")

    def write_output(self, text, clear=False):
        self.output.configure(state="normal")
        if clear:
            self.output.delete("1.0", "end")
        self.output.insert("end", text)
        self.output.see("end")
        self.output.configure(state="disabled")

    def clear_output(self):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")

    def start_project(self):
        if self.busy:
            return
        prompt = self.prompt.get("1.0", "end").strip()
        if not prompt or prompt.startswith("Descreva seu projeto"):
            messagebox.showwarning("Falta a descrição", "Escreva o que deseja criar primeiro.")
            return
        if OpenAI is None:
            messagebox.showerror("Instale os requisitos", "Execute: py -m pip install -r requirements.txt")
            return
        active = [p for p in self.providers if p.get("enabled")]
        if not active:
            messagebox.showwarning("Nenhuma IA ativa", "Ative e salve pelo menos um provedor na aba Provedores de IA.")
            self.tabs.select(self.settings_tab)
            return
        self.busy = True
        self.start_btn.configure(state="disabled")
        self.status.config(text="Trabalhando...", fg="#ffd27d")
        self.write_output("\n=== NOVO PROJETO ===\n", clear=True)
        threading.Thread(target=self.run_agents, args=(prompt, active), daemon=True).start()

    def run_agents(self, prompt, providers):
        errors = []
        result = None
        used = None
        for provider in providers:
            try:
                client = OpenAI(api_key="ollama", base_url=provider["base_url"])
                response = client.chat.completions.create(
                    model=provider["model"],
                    messages=[
                        {"role": "system", "content": "Você é um engenheiro de software experiente. Planeje e implemente a solução. Seja claro, entregue código completo e instruções de execução."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3
                )
                result = response.choices[0].message.content or ""
                used = provider["name"]
                break
            except Exception as exc:
                errors.append(f"{provider['name']}: {exc}")
        if result is None:
            self.root.after(0, self.finish, "Nenhuma IA conseguiu responder.\n\n" + "\n".join(errors), False)
            return

        review = "\n\n=== REVISÃO ===\n"
        for reviewer in providers:
            if reviewer["name"] == used:
                continue
            try:
                client = OpenAI(api_key="ollama", base_url=reviewer["base_url"])
                response = client.chat.completions.create(
                    model=reviewer["model"],
                    messages=[
                        {"role": "system", "content": "Revise a solução como revisor de código. Aponte erros, riscos e melhorias concretas. Não diga que executou testes se não executou."},
                        {"role": "user", "content": "Pedido original:\n" + prompt + "\n\nSolução proposta:\n" + result}
                    ],
                    temperature=0.2
                )
                review += f"Revisor: {reviewer['name']}\n" + (response.choices[0].message.content or "") + "\n"
                break
            except Exception as exc:
                review += f"{reviewer['name']} não conseguiu revisar: {exc}\n"
        final = f"IA principal: {used}\n\n=== SOLUÇÃO ===\n{result}{review}"
        if errors:
            final += "\n\n=== TENTATIVAS ANTERIORES ===\n" + "\n".join(errors)
        self.root.after(0, self.finish, final, True)

    def finish(self, result, success):
        self.write_output(result)
        self.busy = False
        self.start_btn.configure(state="normal")
        self.status.config(text="Concluído" if success else "Falha", fg="#a8e6b0" if success else "#ff8b8b")

if __name__ == "__main__":
    root = tk.Tk()
    app = LimanApp(root)
    root.mainloop()
