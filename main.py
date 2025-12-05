# main.py
# Algoritma Brute Force Knapsack

def get_combination_at_step(step_index, items):
    """
    Fungsi ini mengembalikan kombinasi barang berdasarkan index iterasi (bitmasking).
    Ini digunakan agar UI bisa mengecek satu per satu.
    """
    n = len(items)
    selected_items = []
    current_weight = 0
    current_value = 0
    
    # Mengubah index (misal 5) menjadi biner (00101) untuk menentukan barang mana yang diambil
    # step_index adalah representasi biner dari kombinasi
    for j in range(n):
        if (step_index >> j) & 1:
            item = items[j]
            selected_items.append(item['name'])
            current_weight += item['weight']
            current_value += item['value']
            
    return {
        'combination': selected_items,
        'weight': current_weight,
        'value': current_value
    }

def solve_knapsack_full(capacity, items):
    """
    Menjalankan algoritma sekaligus (untuk mode instan).
    """
    n = len(items)
    total_combinations = 2 ** n 
    best_result = {'max_value': 0, 'combination': [], 'weight': 0}
    
    for i in range(total_combinations):
        data = get_combination_at_step(i, items)
        if data['weight'] <= capacity:
            if data['value'] > best_result['max_value']:
                best_result = {
                    'max_value': data['value'],
                    'combination': data['combination'],
                    'weight': data['weight']
                }
    return best_result