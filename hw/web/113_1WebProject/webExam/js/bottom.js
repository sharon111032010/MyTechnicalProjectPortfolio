
// 初始化當前幻燈片為 0（即第一張幻燈片）
let currentSlide = 0;

// 切換到下一張幻燈片，達到最後一張時自動跳回第一張幻燈片
function nextSlide() {
    // 透過取模運算計算下一個幻燈片的索引，當超過最後一張時自動回到第一張
    currentSlide = (currentSlide + 1) % slides.length;
    updateContent(currentSlide); // 更新頁面上的內容
}

// 為「上一張」按鈕添加點擊事件處理函數
document.getElementById("prev-arrow").addEventListener("click", () => {
    // 透過取模運算計算上一個幻燈片的索引，當索引為 0 時，跳回到最後一張
    currentSlide = (currentSlide - 1 + slides.length) % slides.length;
    updateContent(currentSlide); // 更新頁面上的內容
});

// 為「下一張」按鈕添加點擊事件處理函數
document.getElementById("next-arrow").addEventListener("click", () => {
    nextSlide(); // 呼叫 nextSlide 函數切換到下一張幻燈片
});

// 每 5 秒自動切換到下一張幻燈片
setInterval(nextSlide, 5000);

// 更新頁面上的內容（根據索引來顯示對應的幻燈片）
function updateContent(index) {
    const slide = slides[index]; // 根據索引獲取對應的幻燈片資料

    // 更新頁面上的元素內容
    nameElement.textContent = slide.name; // 更新動物名稱
    subtitleElement.textContent = slide.subtitle; // 更新副標題
    sayElement.textContent = slide.say; // 更新描述或說法
    imageElement.src = slide.image; // 更新圖片來源

    // 更新指示器圓圈的狀態
    indicators.forEach((circle, idx) => {
        // 根據當前索引，將 "filled" 類別應用到對應的圓圈
        circle.classList.toggle("filled", idx === index);
    });
}
