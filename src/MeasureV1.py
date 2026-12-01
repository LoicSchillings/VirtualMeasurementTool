import cv2

def main():
    print('hello world')
    cap = cv2.VideoCapture(0)

    # Check if the webcam is opened correctly
    if not cap.isOpened():
        raise IOError("Cannot open webcam")
    
    ret, frame = cap.read()

    while True:
        ret, frame = cap.read()
        
        cv2.imshow('webcam feed', frame)
        c = cv2.waitKey(1)
        if c == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()