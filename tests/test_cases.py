#farklı durumları test etmek için kullanılan test senaryoları
TEST_CASES = [
    {
        "name": "Greedy karsi ornegi",
        "items": [(10, 60), (20, 100), (30, 120)],
        "capacity": 50,
        "expected": 220
    },
    {
        "name": "Normal durum",
        "items": [(5, 10), (4, 40), (6, 30)],
        "capacity": 10,
        "expected": 70
    },
    {
        "name": "Bos oge listesi",
        "items": [],
        "capacity": 50,
        "expected": 0
    },
    {
        "name": "Sifir kapasite",
        "items": [(10, 60), (20, 100)],
        "capacity": 0,
        "expected": 0
    },
    {
        "name": "Tek oge",
        "items": [(5, 20)],
        "capacity": 5,
        "expected": 20
    },
    {
        "name": "hicbir oge sigmiyor",
        "items": [(10, 60), (20, 100)],
        "capacity": 5,
        "expected": 0
    },
    {
        "name": "Butun ogeler sigiyor",
        "items": [(10, 60), (20, 100), (30, 120)],
        "capacity": 100,
        "expected": 280
    }
]