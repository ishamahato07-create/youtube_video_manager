import json

def load_data():
    
    try:
        with open("youtube_videos","r") as f:
            data=json.load(f)
             
    except FileNotFoundError:
        data=[]
    return data

def save_data(Videos):
    #we need this as a helper function to save data
    with open("youtube_videos","w")as f:
        json.dump(Videos,f)

def list_all_videos(Videos):
    for index, video in enumerate(Videos, start=1): 
        print(f"{index}.video = {video}") 

def add_video(Videos):
    name=input("enter the video name: ")
    time=input("enter the video time: ")
    Videos.append({"name":name,"time":time})
    save_data(Videos)

def delete_video(Videos):
    list_all_videos(Videos)
    index=int(input("enter the index of the video you want to delete: "))
    if 1 <= index and index <= len(Videos):
        Videos.pop(index - 1)
        save_data(Videos)
    else:
        print("invalid index")

def update_video(Videos):
    list_all_videos(Videos)
    index=int(input("enter the index of the video you want to update:"))
    if 1<= index and index<= len(Videos):
        name=input("enter the new video name:")
        time=input("enter the new video output time:")
        Videos[index-1]={"name":name,"time":time}
        save_data(Videos)

def main():
    Videos=load_data()  
    print("youtube video manager")
    print("1. List all videos")
    print("2. add a video")
    print("3. delete a video")
    print("4. update a video")
    print("5. exit")
    choice=int(input("enter your choice: "))
    
    match choice:
        case 1:
            list_all_videos(Videos)
        case 2:
            add_video(Videos)
        case 3:
            delete_video(Videos)
        case 4:
            update_video(Videos)
        case 5:
            exit()
        case _:
            print("invalid choice")
if __name__=="__main__":        
    main()                     
