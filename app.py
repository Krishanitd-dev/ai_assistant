from database import create_database, save_conversation, delete_conversation, make_favorite, get_all_conversations, export_conversation, search_conversations, get_statistics
from services.ai_service import get_ai_response, generate_title
from datetime import datetime
from prompts import TITLE_PROMPT, ASSISTANT_PROMPT


def main():
    create_database()
    while True:
        try:
            print("====== AI Assistant ======")
            print("1. Ask AI")
            print("2. View History")
            print("3. Search History")
            print("4. Delete Conversation")
            print("5. Display Statistics")
            print("6. Export Conversation")
            print("7. Make Favorite")
            print("8. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                prompt = input("Enter your question: ").strip()
                if not prompt:
                    print("Question cnnot be empty.")
                    continue
                title = generate_title(prompt, TITLE_PROMPT)
                response = get_ai_response(prompt, ASSISTANT_PROMPT)
                created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                save_conversation(prompt, title, response, created_at)
                print(f"AI Response: {response}")


            elif choice == '2':
                conversations = get_all_conversations()
                if not conversations:
                    print("No conversations found.")
                else:
                    for id, prompt, title, response, created_at, favorite in conversations:
                        print("\n------View History------")
                        if favorite == 1:
                            print(f"conversation #{id} ⭐")
                        else:
                            print(f"conversation #{id}")
                        print(f"Title: {title}")
                        print(f"question: {prompt}")
                        print(f"Answer: {response}")
                        print(f"Date: {created_at}")

            elif choice == '3':
                keyword = input("Enter search keyword: ").strip()
                
                if not keyword:
                    print("Search keyword cnnot be empty.")
                    continue

                result = search_conversations(keyword)
                if not result:
                    print("No matching conversation found")
                else:
                    for id, prompt, title, response, created_at, favorite in result:
                        print("\n------Search Result------")
                        print(f"conversation #{id}")
                        print(f"question: {prompt}")
                        print(f"Title: {title}")
                        print(f"Answer: {response}")
                        print(f"Date: {created_at}")



            elif choice == '4':
                conversation_id = input("Enter conversation id to delete: ")
                confirm = input("Are you sure? (y/n): ")

                if confirm.lower() == "y":
                    deleted = delete_conversation(conversation_id)

                    if deleted:
                        print ("conversation deleted successfully.")
                    else:
                        print ("conversation not found.")
                else:
                    print("Deletion cancelled.")
                

            elif choice == '5':
                total, today_count, average_count, average_length = get_statistics()
                if total == 0:
                    print("No statistic found")
                else:
                    print("\n------Statistics------")
                    print(f"Total conversation: {total}")
                    print(f"Today's Conversations: {today_count}")
                    print(f"Average Conversations per day: {average_count:.2f}")
                    print(f"Average Response Length: {average_length:.2f}")
                        

            elif choice == '6':
                try:
                    conversation_id = int(input("Enter conversation ID: "))
                except ValueError:
                    print("Please enter a valid conversation ID.")
                    continue
                filename = export_conversation(conversation_id)
                if not filename:
                    print("No matching conversation found")
                else:
                    print(f"Conversation exported successfully.")
                    print(f"Saved as:{filename}")
             
            
            elif choice == '7':
                try:
                    conversation_id = int(input("Enter your favorite conversation's ID: "))
                    
                except ValueError:
                    print("Please enter a valid conversation ID.")
                    continue
                updated = make_favorite(conversation_id)
                if updated == 0:
                       print("Conversation not found.")
                else:
                        print("Conversation marked as favorite.")

            elif choice == '8':
                print("Thank you for using the AI Assistant. Goodbye!")
                break


            else:
                print("Invalid choice. Please try again.")
        except Exception as error:
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
