import json
import os

FILENAME = "bookmarks.json"

def load_data():
    if not os.path.exists(FILENAME):
        return {}
    with open(FILENAME, "r") as file:
        return json.load(file)

def save_data(data):
    with open(FILENAME, "w") as file:
        json.dump(data, file, indent=4)

def calculate_percentage(current, total):
    """Calculates the reading progress as a percentage."""
    if total == 0: return 0
    percent = (current / total) * 100
    return round(percent, 2)

def show_all_progress(bookmarks):
    """Displays a summary of all books in the JSON file."""
    if not bookmarks:
        return
    print("\n--- 📚 Your Reading List ---")
    for title, info in bookmarks.items():
        percent = calculate_percentage(info['current_page'], info['total_pages'])
        print(f"• {title}: {info['current_page']}/{info['total_pages']} pages ({percent}%)")
    print("---------------------------\n")

def main():
    bookmarks = load_data()
    show_all_progress(bookmarks)
    
    book_name = input("Enter the name of the book: ").strip()

    if book_name in bookmarks:
        current = bookmarks[book_name]['current_page']
        total = bookmarks[book_name]['total_pages']
        print(f"Current progress for '{book_name}': {current}/{total} ({calculate_percentage(current, total)}%)")
        
        update = input("Update your page? (yes/no): ").lower()
        if update == 'yes':
            bookmarks[book_name]['current_page'] = int(input("Enter new page: "))
    else:
        total_pages = int(input("Enter total pages: "))
        current_page = int(input("Enter current page: "))
        bookmarks[book_name] = {"total_pages": total_pages, "current_page": current_page}
    
    save_data(bookmarks)
    
    # Final confirmation with the new percentage
    final_info = bookmarks[book_name]
    new_percent = calculate_percentage(final_info['current_page'], final_info['total_pages'])
    print(f"\n✅ Saved! You are now {new_percent}% through '{book_name}'.")

if __name__ == "__main__":
    main()