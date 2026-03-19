const player = document.getElementById("player");
const enemy = document.getElementById("enemy");
const scoreHTML = document.getElementById("score");
const boostsHTML = document.getElementById("boost");
const saida = document.getElementById("saida");

let keys = {};
let playerX = 100;
let playerY = 100;
let playerSpeed = 1;

let boostCharges = 3;
let speedBoost = 1.5;
let boostDuration = 1000;
let scoreForRecharge = 1000;
let nextRecharge = scoreForRecharge;

let enemyX = 600;
let enemyY = 600;
let enemySpeed = 0.01;
let score = 0;

document.addEventListener("keydown", e => {
    keys[e.key] = true;
    saida.textContent = "Você pressionou: " + e.key + " (código: " + e.code + ")";

    if (e.key === " " && boostCharges > 0) {
        boostCharges--;
        playerSpeed *= speedBoost;
        setTimeout(() => {
            playerSpeed /= speedBoost;
        }, boostDuration);
    }
});
document.addEventListener("keyup", e => keys[e.key] = false);

function updatePlayer() {
    if (keys["w"] || keys["W"] || keys["ArrowUp"]) playerY -= playerSpeed;
    if (keys["s"] || keys["S"] || keys["ArrowDown"]) playerY += playerSpeed;
    if (keys["a"] || keys["A"] || keys["ArrowLeft"]) playerX -= playerSpeed;
    if (keys["d"] || keys["D"] || keys["ArrowRight"]) playerX += playerSpeed;

    playerX = Math.max(0, Math.min(window.innerWidth - 40, playerX));
    playerY = Math.max(0, Math.min(window.innerHeight - 40, playerY));

    player.style.left = playerX + "px";
    player.style.top  = playerY + "px";
}

function enemyChase() {
    const dx = playerX - enemyX;
    const dy = playerY - enemyY;
    const dist = Math.sqrt(dx*dx + dy*dy);

    if (dist > 1) {
        enemyX += (dx / dist) * enemySpeed * 0.5;
        enemyY += (dy / dist) * enemySpeed * 0.5;
    }

    enemy.style.left = enemyX + "px";
    enemy.style.top = enemyY + "px";

    score++;
    scoreHTML.textContent = "Pontos: " + score;

    if (score >= nextRecharge) {
        boostCharges = Math.min(boostCharges + 1, 3);
        nextRecharge += scoreForRecharge;
    }
    boostsHTML.textContent = "Boosts: " + boostCharges;

    enemySpeed += 0.003;
    playerSpeed += 0.001;

    if (dist < 40) {
        scoreHTML.textContent = "GAME OVER!";
        alert("Você fez " + score + " pontos!");
        location.reload();
        return;
    }

    updatePlayer();
    requestAnimationFrame(enemyChase);
}

enemyChase();

