
html = r'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#f97316">
<title>Projeto Hinata | Treino de Vôlei</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: #111;
    color: white;
    font-family: Arial, sans-serif;
}

header {
    background: linear-gradient(120deg, #f97316, #b91c1c);
    padding: 30px 20px;
    text-align: center;
}

header h1 {
    font-size: 32px;
    margin: 5px;
}

header p {
    margin: 5px;
}

main {
    max-width: 700px;
    margin: auto;
    padding: 15px;
}

.card {
    background: #222;
    padding: 20px;
    border-radius: 16px;
    margin-bottom: 18px;
    border: 1px solid #444;
}

h2 {
    color: #fb923c;
}

button {
    background: #f97316;
    color: white;
    border: none;
    padding: 13px;
    border-radius: 10px;
    font-weight: bold;
    cursor: pointer;
    margin-top: 8px;
}

button:active {
    transform: scale(.97);
}

.tarefa {
    display: flex;
    gap: 10px;
    padding: 12px;
    background: #333;
    margin: 8px 0;
    border-radius: 10px;
}

input[type="checkbox"] {
    width: 20px;
    height: 20px;
}

input[type="time"] {
    padding: 10px;
    border-radius: 8px;
}

.barra {
    background: #444;
    height: 13px;
    border-radius: 20px;
    overflow: hidden;
}

.progresso {
    background: #f97316;
    width: 0%;
    height: 100%;
    transition: .3s;
}

.numero {
    font-size: 35px;
    font-weight: bold;
    color: #fb923c;
}

footer {
    text-align: center;
    color: #888;
    padding: 25px;
}
</style>
</head>

<body>

<header>
    <h1>🏐 PROJETO HINATA</h1>
    <p>Treine, evolua e nunca desista!</p>
</header>

<main>

<section class="card">
    <h2>🔥 Minha jornada</h2>
    <p>Objetivo: melhorar minha técnica, impulsão e desempenho no vôlei.</p>
    <p>Treine com responsabilidade. Sua saúde vem primeiro!</p>
</section>

<section class="card">
    <h2>⚠️ Cuidados com o braço</h2>
    <p>Você relatou dor no antebraço ao movimentar os braços para saltar.
    Enquanto houver dor, não faça saltos, saques fortes ou movimentos
    que provoquem desconforto. Avise um responsável e procure avaliação
    se a dor persistir ou piorar.</p>
</section>

<section class="card">
    <h2>📅 Treino de hoje</h2>
    <p id="data"></p>
    <div id="tarefas"></div>

    <p>Progresso do dia:</p>
    <div class="barra">
        <div class="progresso" id="progresso"></div>
    </div>
    <p id="porcentagem">0% concluído</p>
</section>

<section class="card">
    <h2>⏱️ Cronômetro</h2>
    <div class="numero" id="tempo">00:30</div>
    <button onclick="iniciar()">Iniciar</button>
    <button onclick="pausar()">Pausar</button>
    <button onclick="reiniciar()">Reiniciar</button>
</section>

<section class="card">
    <h2>🔔 Lembrete diário</h2>
    <p>Escolha o horário para lembrar de conferir sua rotina.</p>
    <input type="time" id="horario" value="17:00">
    <br>
    <button onclick="ativarLembrete()">Ativar lembrete</button>
    <p id="status"></p>
    <small>No navegador, o site precisa estar aberto para verificar o horário.
    No APK Android, podemos usar notificações locais.</small>
</section>

<section class="card">
    <h2>📈 Minha evolução</h2>
    <p>Dias em que registrei meu treino:</p>
    <div class="numero" id="dias">0</div>
    <button onclick="registrarDia()">Registrar dia</button>
</section>

</main>

<footer>
    PROJETO HINATA • HAJIME! 🏐
</footer>

<script>
const atividades = [
    ["Pausa dos movimentos que provocam dor",
     "Não force o antebraço."],
    ["Caminhada leve (opcional)",
     "5 a 10 minutos, somente se estiver sem dor."],
    ["Estudo de vôlei",
     "Assista a uma aula sobre posicionamento e técnica."],
    ["Converse com um responsável",
     "Conte sobre a dor no antebraço."]
];

document.getElementById("data").textContent =
    new Date().toLocaleDateString("pt-BR");

let lista = document.getElementById("tarefas");

atividades.forEach((atividade, i) => {
    let div = document.createElement("div");
    div.className = "tarefa";

    div.innerHTML =
        '<input type="checkbox" onchange="atualizar()">' +
        '<div><b>' + atividade[0] + '</b><br>' +
        '<small>' + atividade[1] + '</small></div>';

    lista.appendChild(div);
});

function atualizar() {
    let caixas = document.querySelectorAll(
        '#tarefas input[type="checkbox"]'
    );

    let concluidas = [...caixas].filter(c => c.checked).length;
    let porcentagem = Math.round(
        concluidas / caixas.length * 100
    );

    document.getElementById("progresso").style.width =
        porcentagem + "%";

    document.getElementById("porcentagem").textContent =
        porcentagem + "% concluído";
}

let segundos = 30;
let intervalo = null;

function mostrarTempo() {
    let min = Math.floor(segundos / 60);
    let seg = segundos % 60;

    document.getElementById("tempo").textContent =
        String(min).padStart(2, "0") + ":" +
        String(seg).padStart(2, "0");
}

function iniciar() {
    if (intervalo) return;

    intervalo = setInterval(() => {
        if (segundos > 0) {
            segundos--;
            mostrarTempo();
        } else {
            pausar();
            alert("Tempo encerrado!");
        }
    }, 1000);
}

function pausar() {
    clearInterval(intervalo);
    intervalo = null;
}

function reiniciar() {
    pausar();
    segundos = 30;
    mostrarTempo();
}

mostrarTempo();

function ativarLembrete() {
    let horario = document.getElementById("horario").value;

    if (!horario) {
        alert("Escolha um horário!");
        return;
    }

    localStorage.setItem("horarioHinata", horario);

    if (!("Notification" in window)) {
        document.getElementById("status").textContent =
            "Seu navegador não oferece notificações.";
        return;
    }

    Notification.requestPermission().then(permissao => {
        if (permissao === "granted") {
            document.getElementById("status").textContent =
                "Permissão concedida! Para lembretes com o site fechado, use o APK.";
        } else {
            document.getElementById("status").textContent =
                "Permita notificações nas configurações do navegador.";
        }
    });
}

function verificarHorario() {
    let horario = localStorage.getItem("horarioHinata");

    if (!horario || !("Notification" in window)) return;

    let agora = new Date();
    let atual =
        String(agora.getHours()).padStart(2, "0") + ":" +
        String(agora.getMinutes()).padStart(2, "0");

    let hoje = agora.toLocaleDateString("pt-BR");
    let ultimo = localStorage.getItem("ultimoAviso");

    if (atual === horario && ultimo !== hoje &&
        Notification.permission === "granted") {

        new Notification("Projeto Hinata 🏐", {
            body: "Hora de conferir sua rotina!"
        });

        localStorage.setItem("ultimoAviso", hoje);
    }
}

setInterval(verificarHorario, 30000);

function registrarDia() {
    let dias = Number(localStorage.getItem("diasHinata") || 0);
    dias++;

    localStorage.setItem("diasHinata", dias);
    document.getElementById("dias").textContent = dias;
}

document.getElementById("dias").textContent =
    localStorage.getItem("diasHinata") || 0;
</script>

</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as arquivo:
    arquivo.write(html)

print("Site criado com sucesso!")
print("Abra o arquivo index.html no navegador.")
