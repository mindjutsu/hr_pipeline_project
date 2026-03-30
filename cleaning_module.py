def clean_heartrate_data(data: list) -> tuple:
    """
    Clean raw heart-rate data by removing malformed or impossible values.
    """
    interim_list = []
    cleaned_list = []
    removed_items = []
    
    for i in range(len(data)):
        interim_list.append(data[i].strip())
        if interim_list[i].isdigit():
            cleaned_list.append(interim_list[i])
        else:
            removed_items.append(interim_list[i])

    
    return(cleaned_list,removed_items)


