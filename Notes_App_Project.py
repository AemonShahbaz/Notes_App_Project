import json
from datetime import datetime

Notes_file = 'notesApp.json'

def save_notes(title, content):
    notes={
        'title' : title,
        'content' : content,
        'date/time' : str(datetime.now())
    }
    
    all_notes = load_notes()

    all_notes.append(notes)

    try:
        with open(Notes_file, 'w') as file:
            json.dump(all_notes, file, indent = 2)
            print('notes save successfully')
    except:
        print('Error! Saving notes.')

def load_notes():

    try:
        with open(Notes_file,'r') as file:
            fileload= json.load(file)
            return fileload
    except FileNotFoundError:
        return []
    except:
        print('Error reading notes')
        return []

def show_all_notes():
    """Display all notes nicely"""
    notes = load_notes()
    
    if not notes:
        print(" No notes found!")
        return
    
    print(f" You have {len(notes)} notes:")
    print("-" * 40)
    
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note['title']}")
        print(f"   Time: {note['date/time'][:19]}")
        print(f"   Content: {note['content'][:50]}...")  # First 50 characters
        print("-" * 40)
    
def show_full_notes():
    """Show complete note by number"""
    notes = load_notes()
    
    if not notes:
        print("📝 No notes found!")
        return
    
    try:
        num = int(input(f"Enter note number (1-{len(notes)}): "))
        note = notes[num - 1]  # Lists start from 0
        
        print("\n" + "="*50)
        print(f"Title: {note['title']}")
        print(f"Time: {note['time'][:19]}")
        print("="*50)
        print(note['content'])
        print("="*50)
        
    except (ValueError, IndexError):
        print(" Invalid note number!")

def search_notes():
    """Find notes containing search word"""
    search_word = input("Enter word to search: ").lower()
    notes = load_notes()
    
    found = []
    for note in notes:
        if (search_word in note['title'].lower() or 
            search_word in note['content'].lower()):
            found.append(note)
    
    if found:
        print(f"🔍 Found {len(found)} notes:")
        for note in found:
            print(f"- {note['title']}")
    else:
        print(" No notes found with that word!")

def add_note_with_category():
    """Add note with a simple tag"""
    title = input("Enter note title: ")
    content = input("Enter note content: ")
    category = input("Enter category (optional): ")
    
    # Add category to title if provided
    if category:
        title = f"[{category}] {title}"
    
    save_notes(title, content)

def main_menu():
    """Main menu for the app"""
    while True:
        print("\n" + "="*30)
        print("      MY NOTES APP")
        print("="*30)
        print("1. Add new note")
        print("2. Show all notes")
        print("3. Read full note")
        print("4. Search notes")
        print("5. Add note with category")
        print("6. Exit")
        print("="*30)
        
        choice = input("Choose (1-6): ")
        
        if choice == '1':
            title = input("Note title: ")
            content = input("Note content: ")
            save_notes(title, content)
            
        elif choice == '2':
            show_all_notes()
            
        elif choice == '3':
            show_all_notes()
            show_full_notes()
            
        elif choice == '4':
            search_notes()
            
        elif choice == '5':
            add_note_with_category()
            
        elif choice == '6':
            print("👋 Goodbye!")
            break
            
        else:
            print(" Invalid choice! Try again.")

# Run the app
if __name__ == "__main__":
    main_menu()