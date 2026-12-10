let selectedMood = "";

document.querySelectorAll(".mood").forEach(box => {
    box.addEventListener("click", () => {
        document.querySelectorAll(".mood").forEach(m => m.classList.remove("selected"));
        box.classList.add("selected");
        selectedMood = box.getAttribute("data-mood");
    });
});

document.querySelector(".save-mood").addEventListener("click", () => {
    if (selectedMood === "") {
        document.getElementById("statusMsg").innerText = "Please select your mood!";
        return;
    }

    document.getElementById("statusMsg").innerText =
        `Mood saved successfully: ${selectedMood} ❤️`;
});
