def data_range(data: list) -> float:
    """
    """
    min = data[0]
    max = data[0]
    
    for line in data:
        if max < line:
            max = line

        if min > line:
            min = line
    return((int(max)-int(min))/2)

def median(data: list) -> float:
    remaining = list(data)
    sorted_list = []

    for i in range(len(data)):
        min_val = remaining[0]
        for line in remaining:
            if int(min_val) > int(line):
                min_val = line
        sorted_list.append(min_val)
        remaining.remove(min_val)

    mid = len(sorted_list) // 2
    if len(sorted_list) % 2 == 0:
        return round((sorted_list[mid - 1] + sorted_list[mid]) / 2, 2)
    else:
        return round(int(sorted_list[mid]), 2)
    
def dt_average(data: list) -> float:
    sum = 0
    for i in range(len(data)):
        sum += int(data[i])
    
    return(round(float(sum/i)),2)