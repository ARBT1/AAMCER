from config.config import Configargs
from integration.enhanced_framework import EnhancedMaterialFramework

class EnModelTrain:
    def __init__(self) -> None:
        self.config = Configargs()
        self.framework = EnhancedMaterialFramework(self.config)

    
    def train(self):
        self.framework.enhanced_train_model()
    
    def eval(self):
        self.framework.evaluate_model()
    
    def predict(self):
        self.framework.predict()
    
    def save(self):
        self.framework.save_model()
    
    def load(self):
        self.framework.load_model()
    
    def run(self):
        self.train()
        self.eval()
        self.predict()
        self.save()
        self.load()

if __name__ == "__main__":
    en_train = EnModelTrain()
    en_train.run()
