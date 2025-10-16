import cv2

def main():
    image_path = 'C:\\Users\\User\\Desktop\\After class projects\\flowerimage.jpg' 

    image = cv2.imread(image_path)

    if image is None:
        print("can't load image")
        return

    print("Image loaded") 

    size = {
        'small': (200, 200),
        'medium': (400, 400),
        'large': (600, 600)
    }

    for size_name, dimensions in size.items():
        othersize = cv2.resize(image, dimensions)  
        cv2.imshow(f"{size_name.capitalize()} Image", othersize)
        cv2.imwrite(f"input_image_{size_name}.jpg", othersize)  
        print(f"image resized to {dimensions[0]}x{dimensions[1]}")

    print("resized image. press any key to exit")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    print("done")

if __name__ == "__main__":
    main()




        


