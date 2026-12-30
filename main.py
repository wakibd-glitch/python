import cv2
import numpy as np
import matplotlib.pyplot as plt


def display_image(title, image):
    plt.figure(figsize=(8, 8))

    if len(image.shape) == 2:
        plt.imshow(image, cmap='gray')
    else:
        plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

    plt.title(title)
    plt.axis('off')
    plt.show()


def interactive_edge_detection(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display_image("Original Greyscale Image", gray_image)

    print("Select an option")
    print("1. Sobel")
    print("2. Canny")
    print("3. Laplacian")
    print("4. Gaussian")
    print("5. Median")
    print("6. Exit")

    while True:
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            sobel_x = cv2.Sobel(
                gray_image, cv2.CV_64F, 1, 0, ksize=3
            )
            sobel_y = cv2.Sobel(
                gray_image, cv2.CV_64F, 0, 1, ksize=3
            )

            combined_sobel = cv2.bitwise_or(
                cv2.convertScaleAbs(sobel_x),
                cv2.convertScaleAbs(sobel_y)
            )

            display_image("Sobel Edge Detection", combined_sobel)

        elif choice == "2":
            print("Adjust thresholds for Canny (default: 100 and 200)")

            lower_thresh = int(input("Enter lower threshold: "))
            upper_thresh = int(input("Enter upper threshold: "))

            edges = cv2.Canny(
                gray_image, lower_thresh, upper_thresh
            )

            display_image("Canny Edge Detection", edges)

        elif choice == "3":
            laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)

            display_image(
                "Laplacian Edge Detection",
                cv2.convertScaleAbs(laplacian)
            )

        elif choice == "4":
            print("Adjust kernel size for Gaussian blur (default: 5)")

            kernel_size = int(input("Enter kernel size (odd number): "))

            if kernel_size <= 0 or kernel_size % 2 == 0:
                print("Kernel size must be a positive odd number.")
                continue

            blurred = cv2.GaussianBlur(
                image, (kernel_size, kernel_size), 0
            )

            display_image("Gaussian Smoothed Image", blurred)

        elif choice == "5":
            print("Adjust kernel size for Median filtering (default: 5)")

            kernel_size = int(input("Enter kernel size (odd number): "))

            if kernel_size <= 1 or kernel_size % 2 == 0:
                print("Kernel size must be an odd number greater than 1.")
                continue

            median_filtered = cv2.medianBlur(image, kernel_size)

            display_image("Median Filtered Image", median_filtered)

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 6.")


interactive_edge_detection("image.jpg")