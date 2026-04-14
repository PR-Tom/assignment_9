def calculate_average_score(file_path):
    total_sum = 0
    student_count = 0

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    parts = line.split(',')
                    if len(parts) == 2:
                        name = parts[0].strip()
                        score = float(parts[1].strip())

                        total_sum += score
                        student_count += 1
                except ValueError:
                    print(f"Skipping line with invalid score format: {line}")
        if student_count == 0:
            return 0.0
        return total_sum / student_count
    except FileNotFoundError:
        print("Error: The specified file was not found.")
        return None
