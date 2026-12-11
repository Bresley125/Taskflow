
// TASKFLOW JAVASCRIPT

// 1. Display today's date
const today = new Date();

const dateElement = document.getElementById("current-date");

if (dateElement) {
    dateElement.textContent = today.toLocaleDateString("en-US", {
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric"
    });
}


// 2. Search tasks
const searchInput = document.getElementById("search");

if (searchInput) {
    searchInput.addEventListener("input", function () {
        const searchValue = this.value.toLowerCase();

        document.querySelectorAll(".task-card").forEach(task => {
            const taskText = task.textContent.toLowerCase();

            task.style.display = taskText.includes(searchValue)
                ? "flex"
                : "none";
        });
    });
}


// 3. Filter tasks by category
const categoryFilter = document.getElementById("category-filter");

if (categoryFilter) {
    categoryFilter.addEventListener("change", function () {
        const selectedCategory = this.value;

        document.querySelectorAll(".task-card").forEach(task => {
            const category = task.dataset.category;

            task.style.display =
                selectedCategory === "All" ||
                category === selectedCategory
                    ? "flex"
                    : "none";
        });
    });
}


// 4. Confirm before deleting tasks
document.querySelectorAll(".delete-button").forEach(button => {
    button.addEventListener("click", function (event) {
        const confirmed = confirm("Are you sure you want to delete this task?");

        if (!confirmed) {
            event.preventDefault();
        }
    });
});



