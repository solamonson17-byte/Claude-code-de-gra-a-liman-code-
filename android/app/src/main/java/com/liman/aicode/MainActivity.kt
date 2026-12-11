package com.liman.aicode

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val Purple = Color(0xFF9B59F6)
private val Background = Color(0xFF100D18)
private val Panel = Color(0xFF21182F)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(colorScheme = darkColorScheme(primary = Purple, background = Background, surface = Panel)) {
                LimanApp()
            }
        }
    }
}

@Composable
fun LimanApp() {
    var prompt by remember { mutableStateOf("") }
    var messages by remember {
        mutableStateOf(listOf("Liman AI Code: Olá! Esta é a versão Android beta. A conexão com as IAs online será adicionada em uma atualização."))
    }

    Surface(modifier = Modifier.fillMaxSize(), color = Background) {
        Column(modifier = Modifier.fillMaxSize().padding(16.dp)) {
            Text("LIMAN AI CODE", color = Purple, fontSize = 25.sp)
            Text("ANDROID • VERSÃO BETA", color = Color.LightGray, fontSize = 12.sp)
            Spacer(Modifier.height(16.dp))
            Surface(color = Panel, shape = RoundedCornerShape(16.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(14.dp)) {
                    Text("Seu assistente de programação", color = Color.White, fontSize = 17.sp)
                    Spacer(Modifier.height(6.dp))
                    Text("Em breve: Qwen para criar código e DeepSeek para revisar.", color = Color.LightGray, fontSize = 13.sp)
                }
            }
            Spacer(Modifier.height(14.dp))
            Text("CONVERSA", color = Purple, fontSize = 13.sp)
            Spacer(Modifier.height(8.dp))
            LazyColumn(modifier = Modifier.weight(1f).fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                items(messages) { message ->
                    Surface(color = Panel, shape = RoundedCornerShape(12.dp), modifier = Modifier.fillMaxWidth()) {
                        Text(message, color = Color.White, modifier = Modifier.padding(12.dp), fontSize = 14.sp)
                    }
                }
            }
            OutlinedTextField(value = prompt, onValueChange = { prompt = it }, modifier = Modifier.fillMaxWidth(), label = { Text("Descreva o que deseja programar") }, shape = RoundedCornerShape(12.dp))
            Spacer(Modifier.height(8.dp))
            Button(onClick = {
                if (prompt.isNotBlank()) {
                    messages = messages + "Você: " + prompt
                    messages = messages + "Liman: A interface está funcionando! A conexão com as IAs será ativada em uma próxima versão."
                    prompt = ""
                }
            }, modifier = Modifier.fillMaxWidth(), colors = ButtonDefaults.buttonColors(containerColor = Purple)) {
                Text("Enviar mensagem")
            }
            Spacer(Modifier.height(8.dp))
            Text("Beta: ainda não conectado a um serviço de IA.", color = Color.Gray, fontSize = 11.sp, modifier = Modifier.align(Alignment.CenterHorizontally))
        }
    }
}
