package com.liman.aicode

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val Purple = Color(0xFFAA55F5)
private val Background = Color(0xFF100B18)
private val Panel = Color(0xFF251633)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(colorScheme = darkColorScheme(primary = Purple, background = Background, surface = Panel)) {
                LimanMenu()
            }
        }
    }
}

@Composable
fun LimanMenu() {
    var page by remember { mutableStateOf("Início") }
    Surface(modifier = Modifier.fillMaxSize(), color = Background) {
        Column(
            modifier = Modifier.fillMaxSize().padding(20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text("♛", color = Purple, fontSize = 62.sp)
            Text("LIMAN", color = Color.White, fontSize = 36.sp, fontWeight = FontWeight.Black)
            Text("AI CODE", color = Purple, fontSize = 27.sp, fontWeight = FontWeight.Bold)
            Text("ANDROID • BETA 1.0", color = Color.LightGray, fontSize = 12.sp)
            Spacer(Modifier.height(26.dp))
            Text(if (page == "Início") "Bem-vindo!" else page, color = Color.White, fontSize = 27.sp, fontWeight = FontWeight.Bold)
            Text("Seu assistente de programação", color = Color.LightGray, fontSize = 14.sp)
            Spacer(Modifier.height(24.dp))
            InfoCard("QWEN", "IA principal • geração de código")
            Spacer(Modifier.height(12.dp))
            InfoCard("DEEPSEEK", "Revisor • análise de código")
            Spacer(Modifier.height(24.dp))
            MenuButton("＋  Criar projeto") { page = "Criar projeto" }
            MenuButton("⌘  Revisar código") { page = "Revisar código" }
            MenuButton("▤  Histórico") { page = "Histórico" }
            MenuButton("⬇  Atualizações") { page = "Atualizações" }
            Spacer(Modifier.weight(1f))
            if (page != "Início") {
                Text("Esta área será implementada nas próximas versões.", color = Color.LightGray, fontSize = 12.sp)
                TextButton(onClick = { page = "Início" }) { Text("Voltar ao início") }
            }
            Text("BETA • Conexão com IA ainda não ativada", color = Color.Gray, fontSize = 11.sp)
        }
    }
}

@Composable
fun InfoCard(title: String, subtitle: String) {
    Surface(color = Panel, shape = RoundedCornerShape(18.dp), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Text(title, color = Purple, fontSize = 18.sp, fontWeight = FontWeight.Bold)
            Text(subtitle, color = Color.White, fontSize = 13.sp)
        }
    }
}

@Composable
fun MenuButton(label: String, onClick: () -> Unit) {
    Button(
        onClick = onClick,
        modifier = Modifier.fillMaxWidth().padding(vertical = 5.dp).height(54.dp),
        shape = RoundedCornerShape(15.dp),
        colors = ButtonDefaults.buttonColors(containerColor = Panel)
    ) {
        Text(label, color = Color.White, fontSize = 16.sp)
    }
}
