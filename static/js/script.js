// ===================================
// 1. SHOPPING CART
// ===================================

let cart = [];


// ===================================
// 2. LOAD PRODUCTS FROM FLASK
// ===================================

async function loadProducts() {

    try {

        const response = await fetch("/products");

        const products = await response.json();

        displayProducts(products);

    } catch (error) {

        console.error("Product loading error:", error);

    }

}


// ===================================
// 3. SEARCH PRODUCTS
// ===================================

async function searchProducts() {

    const keyword = document.getElementById("searchInput").value;

    try {

        const response = await fetch(
            `/search?q=${encodeURIComponent(keyword)}`
        );

        const products = await response.json();

        displayProducts(products);

    } catch (error) {

        console.error("Search error:", error);

    }

}


// ===================================
// 4. DISPLAY PRODUCTS
// ===================================

function displayProducts(products) {

    const productList = document.getElementById("productList");

    productList.innerHTML = "";

    if (products.length === 0) {

        productList.innerHTML = "<p>No products found.</p>";

        return;

    }

    products.forEach(product => {

        productList.innerHTML += `

            <div class="card">

                <h3>${product.name}</h3>

                <p>${product.description}</p>

                <p class="price">₹${product.price}</p>

                <p>Category: ${product.category}</p>

                <p>Stock: ${product.stock}</p>

                <button onclick="addToCart(${product.id})">
                    Add to Cart
                </button>

            </div>

        `;

    });

}


// ===================================
// 5. ADD PRODUCTS TO CART
// ===================================

function addToCart(productId) {

    const productCard = document.querySelector(
        `button[onclick="addToCart(${productId})"]`
    );

    if (!productCard) return;

    const card = productCard.closest(".card");

    const existingItem = cart.find(item => item.id === productId);

    if (existingItem) {

        existingItem.quantity++;

    } else {

        cart.push({

            id: productId,

            name: card.querySelector("h3").textContent,

            price: Number(
                card.querySelector(".price").textContent.replace("₹", "")
            ),

            quantity: 1

        });

    }

    displayCart();

}


// ===================================
// 6. DISPLAY CART
// ===================================

function displayCart() {

    const cartItems = document.getElementById("cartItems");

    cartItems.innerHTML = "";

    if (cart.length === 0) {

        cartItems.textContent = "Your cart is empty.";

    }

    let total = 0;

    cart.forEach(item => {

        const itemTotal = item.price * item.quantity;

        total += itemTotal;

        cartItems.innerHTML += `

            <div class="cart-item">

                <span>${item.name} - ₹${item.price}</span>

                <div class="quantity">

                    <button onclick="changeQuantity(${item.id}, -1)">-</button>

                    ${item.quantity}

                    <button onclick="changeQuantity(${item.id}, 1)">+</button>

                    <button onclick="removeFromCart(${item.id})">Remove</button>

                </div>

                <strong>₹${itemTotal}</strong>

            </div>

        `;

    });

    document.getElementById("cartTotal").textContent =
        `Total: ₹${total.toFixed(2)}`;

}


// ===================================
// 7. CHANGE PRODUCT QUANTITY
// ===================================

function changeQuantity(productId, change) {

    const item = cart.find(item => item.id === productId);

    if (!item) return;

    item.quantity += change;

    if (item.quantity <= 0) {

        removeFromCart(productId);

    } else {

        displayCart();

    }

}


// ===================================
// 8. REMOVE PRODUCT
// ===================================

function removeFromCart(productId) {

    cart = cart.filter(item => item.id !== productId);

    displayCart();

}


// ===================================
// 9. SCROLL TO CART
// ===================================

function scrollToCart() {

    document.getElementById("cart").scrollIntoView({

        behavior: "smooth"

    });

}


// ===================================
// 10. OPEN AND CLOSE CHATBOT
// ===================================

function toggleChat() {

    const chatWindow = document.getElementById("chatWindow");

    chatWindow.style.display =
        chatWindow.style.display === "block" ? "none" : "block";

}


// ===================================
// 11. DISPLAY CHAT MESSAGES
// ===================================

function addMessage(message, className) {

    const chatMessages = document.getElementById("chatMessages");

    const messageDiv = document.createElement("div");

    messageDiv.className = "message " + className;

    messageDiv.textContent = message;

    chatMessages.appendChild(messageDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageDiv;

}


// ===================================
// 12. CONNECT CHATBOT TO FLASK
// ===================================

async function sendMessage() {

    const input = document.getElementById("chatInput");

    const question = input.value.trim();

    if (!question) return;

    addMessage(question, "user-message");

    input.value = "";

    const loadingMessage = addMessage(
        "Thinking...",
        "bot-message"
    );

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                message: question

            })

        });

        const data = await response.json();

        if (!response.ok) {

            throw new Error(data.error || "Chat request failed");

        }

        loadingMessage.textContent = data.reply;

    } catch (error) {

        loadingMessage.textContent =
            "Sorry, something went wrong. Please try again.";

        console.error("Chatbot error:", error);

    }

}


// ===================================
// 13. LOAD PRODUCTS WHEN PAGE OPENS
// ===================================

loadProducts();