document.addEventListener('DOMContentLoaded', function() {
    const moodList = document.getElementById('mood-list');
    const modeButtons = document.querySelectorAll('.mode-button');

    modeButtons.forEach(button => {
        button.addEventListener('click', function() {
            const mood = button.getAttribute('data-mode');
            const now = new Date();
            const date = now.toLocaleDateString();
            const time = now.toLocaleTimeString();

            const moodEntry = document.createElement('li');
            moodEntry.textContent = `${mood} - ${date} ${time}`;
            moodList.appendChild(moodEntry);
        });
    });
});
