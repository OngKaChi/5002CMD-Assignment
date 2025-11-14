# baby_products.py

from Hash_Table import HashTable

class BabyProduct:
    def __init__(self, product_id, name, category, price, stock):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name} ({self.category}) - RM{self.price} | Stock: {self.stock}"

# Create hash table for product storage
inventory = HashTable(10)

# Predefined products
products = [
    BabyProduct(1, "Baby Diaper (Newborn)", "Hygiene", 25.90, 120),
    BabyProduct(2, "Baby Milk Powder (Regular)", "Nutrition", 78.50, 45),
    BabyProduct(3, "Baby Lotion (Aloe Vera)", "Skincare", 32.00, 80),
    BabyProduct(4, "Baby Wipes (Sensitive)", "Hygiene", 15.90, 200),
    BabyProduct(5, "Baby Diaper (Medium)", "Hygiene", 26.50, 110),
    BabyProduct(6, "Baby Milk Powder (Soy)", "Nutrition", 81.00, 50),
    BabyProduct(7, "Baby Lotion (Lavender)", "Skincare", 33.00, 75),
    BabyProduct(8, "Baby Wipes (Unscented)", "Hygiene", 16.20, 190),
    BabyProduct(9, "Baby Diaper (Large)", "Hygiene", 27.00, 100),
    BabyProduct(10, "Baby Milk Powder (Lactose-Free)", "Nutrition", 82.90, 42),
    BabyProduct(11, "Baby Lotion (Fragrance-Free)", "Skincare", 31.50, 85),
    BabyProduct(12, "Baby Wipes (Aloe)", "Hygiene", 15.50, 210),
    BabyProduct(13, "Baby Shampoo (Tear-Free)", "Skincare", 22.50, 100),
    BabyProduct(14, "Baby Bottle (240ml)", "Feeding", 18.90, 150),
    BabyProduct(15, "Baby Blanket (Blue)", "Comfort", 45.00, 60),
    BabyProduct(16, "Baby Pacifier (Round)", "Feeding", 12.00, 180),
    BabyProduct(17, "Baby Diaper (XL)", "Hygiene", 28.00, 95),
    BabyProduct(18, "Baby Milk Powder (Honey)", "Nutrition", 80.50, 47),
    BabyProduct(19, "Baby Lotion (Oat Milk)", "Skincare", 33.20, 78),
    BabyProduct(20, "Baby Wipes (Extra Soft)", "Hygiene", 16.00, 205),
    BabyProduct(21, "Baby Shampoo (Lavender)", "Skincare", 23.00, 90),
    BabyProduct(22, "Baby Bottle (120ml)", "Feeding", 15.50, 180),
    BabyProduct(23, "Baby Blanket (Pink)", "Comfort", 46.00, 55),
    BabyProduct(24, "Baby Pacifier (Orthodontic)", "Feeding", 13.00, 175),
    BabyProduct(25, "Baby Diaper (Night Use)", "Hygiene", 29.00, 90),
    BabyProduct(26, "Baby Milk Powder (Vanilla)", "Nutrition", 79.50, 48),
    BabyProduct(27, "Baby Lotion (Coconut)", "Skincare", 34.00, 72),
    BabyProduct(28, "Baby Wipes (Chamomile)", "Hygiene", 15.70, 220),
    BabyProduct(29, "Baby Shampoo (Gentle)", "Skincare", 22.00, 95),
    BabyProduct(30, "Baby Bottle (300ml)", "Feeding", 19.90, 140),
    BabyProduct(31, "Baby Blanket (Grey)", "Comfort", 44.50, 65),
    BabyProduct(32, "Baby Pacifier (Glow)", "Feeding", 14.00, 170),
    BabyProduct(33, "Baby Diaper (Small)", "Hygiene", 25.00, 130),
    BabyProduct(34, "Baby Milk Powder (Stage 1)", "Nutrition", 76.90, 52),
    BabyProduct(35, "Baby Lotion (Vitamin E)", "Skincare", 33.80, 74),
    BabyProduct(36, "Baby Wipes (Aloe Vera)", "Hygiene", 15.80, 210),
    BabyProduct(37, "Baby Shampoo (Aloe)", "Skincare", 22.30, 105),
    BabyProduct(38, "Baby Bottle (360ml)", "Feeding", 20.00, 135),
    BabyProduct(39, "Baby Blanket (Yellow)", "Comfort", 45.80, 58),
    BabyProduct(40, "Baby Pacifier (Classic)", "Feeding", 11.80, 185),
    BabyProduct(41, "Baby Diaper (Economy Pack)", "Hygiene", 23.90, 150),
    BabyProduct(42, "Baby Milk Powder (Stage 2)", "Nutrition", 80.00, 46),
    BabyProduct(43, "Baby Lotion (Shea Butter)", "Skincare", 32.50, 82),
    BabyProduct(44, "Baby Wipes (Cucumber)", "Hygiene", 16.00, 205),
    BabyProduct(45, "Baby Shampoo (Natural)", "Skincare", 23.20, 98),
    BabyProduct(46, "Baby Bottle (Glass 240ml)", "Feeding", 25.00, 120),
    BabyProduct(47, "Baby Blanket (White)", "Comfort", 47.00, 55),
    BabyProduct(48, "Baby Pacifier (Silicone)", "Feeding", 12.50, 175),
    BabyProduct(49, "Baby Diaper (Organic Cotton)", "Hygiene", 30.00, 85),
    BabyProduct(50, "Baby Milk Powder (Goat Milk)", "Nutrition", 85.90, 40),
    BabyProduct(51, "Baby Lotion (Chamomile)", "Skincare", 33.00, 77),
    BabyProduct(52, "Baby Wipes (Vitamin E)", "Hygiene", 15.90, 210),
    BabyProduct(53, "Baby Shampoo (Oat Extract)", "Skincare", 22.70, 99),
    BabyProduct(54, "Baby Bottle (Anti-Colic)", "Feeding", 21.00, 130),
    BabyProduct(55, "Baby Blanket (Mint Green)", "Comfort", 46.80, 62),
    BabyProduct(56, "Baby Pacifier (Animal Design)", "Feeding", 13.20, 160),
    BabyProduct(57, "Baby Diaper (Premium)", "Hygiene", 31.00, 80),
    BabyProduct(58, "Baby Milk Powder (Organic)", "Nutrition", 88.00, 35),
    BabyProduct(59, "Baby Lotion (Cocoa Butter)", "Skincare", 34.20, 70),
    BabyProduct(60, "Baby Wipes (Herbal)", "Hygiene", 16.10, 195),
    BabyProduct(61, "Baby Shampoo (Coconut)", "Skincare", 23.50, 93),
    BabyProduct(62, "Baby Bottle (Wide Neck)", "Feeding", 22.50, 125),
    BabyProduct(63, "Baby Blanket (Patterned)", "Comfort", 48.00, 54),
    BabyProduct(64, "Baby Pacifier (Airflow)", "Feeding", 13.50, 168),
    BabyProduct(65, "Baby Diaper (Ultra Dry)", "Hygiene", 28.90, 88),
    BabyProduct(66, "Baby Milk Powder (Probiotic)", "Nutrition", 82.00, 44),
    BabyProduct(67, "Baby Lotion (Rice Milk)", "Skincare", 32.80, 76),
    BabyProduct(68, "Baby Wipes (Eco-Friendly)", "Hygiene", 16.40, 185),
    BabyProduct(69, "Baby Shampoo (Herbal)", "Skincare", 22.90, 97),
    BabyProduct(70, "Baby Bottle (Silicone)", "Feeding", 23.00, 122),
    BabyProduct(71, "Baby Blanket (Cotton)", "Comfort", 47.20, 59),
    BabyProduct(72, "Baby Pacifier (Soft Tip)", "Feeding", 12.80, 173),
    BabyProduct(73, "Baby Diaper (Newborn Premium)", "Hygiene", 29.50, 92),
    BabyProduct(74, "Baby Milk Powder (Stage 3)", "Nutrition", 79.80, 48),
    BabyProduct(75, "Baby Lotion (Avocado)", "Skincare", 34.00, 73),
    BabyProduct(76, "Baby Wipes (Cotton Touch)", "Hygiene", 15.60, 200),
    BabyProduct(77, "Baby Shampoo (Vitamin B5)", "Skincare", 23.10, 96),
    BabyProduct(78, "Baby Bottle (Slim)", "Feeding", 18.50, 155),
    BabyProduct(79, "Baby Blanket (Soft Plush)", "Comfort", 49.00, 52),
    BabyProduct(80, "Baby Pacifier (Mini)", "Feeding", 11.90, 178),
    BabyProduct(81, "Baby Diaper (Night Comfort)", "Hygiene", 27.90, 93),
    BabyProduct(82, "Baby Milk Powder (Stage 4)", "Nutrition", 81.50, 46),
    BabyProduct(83, "Baby Lotion (Olive Oil)", "Skincare", 33.50, 75),
    BabyProduct(84, "Baby Wipes (Fragrance-Free)", "Hygiene", 15.80, 210),
    BabyProduct(85, "Baby Shampoo (Natural Herbs)", "Skincare", 22.60, 94),
    BabyProduct(86, "Baby Bottle (Twin Pack)", "Feeding", 35.00, 115),
    BabyProduct(87, "Baby Blanket (Flannel)", "Comfort", 46.50, 63),
    BabyProduct(88, "Baby Pacifier (Twin Pack)", "Feeding", 20.00, 150),
    BabyProduct(89, "Baby Diaper (XL Premium)", "Hygiene", 31.50, 85),
    BabyProduct(90, "Baby Milk Powder (Stage 5)", "Nutrition", 83.00, 43),
    BabyProduct(91, "Baby Lotion (Shea & Aloe)", "Skincare", 32.90, 79),
    BabyProduct(92, "Baby Wipes (Aloe Mix)", "Hygiene", 16.30, 190),
    BabyProduct(93, "Baby Shampoo (Soothing)", "Skincare", 22.80, 99),
    BabyProduct(94, "Baby Bottle (Glass 300ml)", "Feeding", 26.00, 110),
    BabyProduct(95, "Baby Blanket (Thick Cotton)", "Comfort", 48.50, 58),
    BabyProduct(96, "Baby Pacifier (Clip Set)", "Feeding", 21.50, 140),
    BabyProduct(97, "Baby Diaper (Dry Fit)", "Hygiene", 28.20, 98),
    BabyProduct(98, "Baby Milk Powder (High Iron)", "Nutrition", 82.20, 45),
    BabyProduct(99, "Baby Lotion (Gentle Care)", "Skincare", 33.10, 76),
    BabyProduct(100, "Baby Wipes (Organic Cotton)", "Hygiene", 16.50, 185)
]

# Insert products
for product in products:
    inventory.insert(product.product_id, product)
