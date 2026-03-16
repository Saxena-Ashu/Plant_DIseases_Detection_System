import os
import argparse
from ml_model import PlantDiseaseModel


def main():
    parser = argparse.ArgumentParser(description='Train Plant Disease Detection Model')
    parser.add_argument('--dataset', type=str, required=True, 
                       help='Path to dataset directory (should contain subdirectories for each class)')
    parser.add_argument('--epochs', type=int, default=20, help='Number of training epochs')
    parser.add_argument('--batch_size', type=int, default=32, help='Batch size for training')
    
    args = parser.parse_args()
    
    # Initialize model
    model = PlantDiseaseModel()
    
    # Train the model
    print(f"Training model with dataset: {args.dataset}")
    print(f"Epochs: {args.epochs}, Batch size: {args.batch_size}")
    
    try:
        history = model.train_model(
            dataset_path=args.dataset,
            epochs=args.epochs,
            batch_size=args.batch_size
        )
        
        print("Training completed successfully!")
        print(f"Final training accuracy: {history.history['accuracy'][-1]:.4f}")
        print(f"Final validation accuracy: {history.history['val_accuracy'][-1]:.4f}")
        
    except Exception as e:
        print(f"Error during training: {e}")

if __name__ == '__main__':
    main()