const frutas = ['maça', 'banana', 'uva', 'laranja', 'kiwi', 'abacaxi'];
const lista = document.getElementById('lista');
frutas [7] = 'caqui'


function mostraparte1() {
    lista.innerHTML = "<strong>Parte1:</strong> " + frutas.join("-");
}


function mostraparte2() {
    let filtradas = [];

    for (let i = 0; i < frutas.length; i++) {
        if (frutas[i].length >4) {
            filtradas.push(frutas[i]);
        }
    }

    lista.innerHTML = "<strong>Parte 2:</strong> " + filtradas.join(" - ");
}

function mostrarParte3() {
  let resultado ="<strong>Parte3:<strong> ";

  for (let fruta of frutas) {
    resultado += fruta.toUpperCase() + " - ";

  }

  resultado += "<br><br><em>(As frutas foram transformadas em letras maiuscula"
  lista.innerHTML = resultado;
}