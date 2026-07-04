console.log("Aura Jathi JavaScript Loaded Successfully!");console.log("AJAX Cart System Loaded");

document.addEventListener("click", function (e) {
    if (e.target.classList.contains("add-to-cart-btn")) {

        let productId = e.target.getAttribute("data-product-id");

        fetch(`/add-to-cart/${productId}/`, {
            method: "GET",
            headers: {
                "X-Requested-With": "XMLHttpRequest"
            }
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                alert(data.message);
            }
        });
    }
});