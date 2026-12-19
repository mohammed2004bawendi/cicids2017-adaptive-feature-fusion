import torch
import torch.nn as nn


class CNNOzellikCikarici(nn.Module):
    """
    RGB, GAF ve RP görüntülerinden
    32 boyutlu özellik vektörü çıkarır.
    """

    def __init__(self, giris_kanali):
        super().__init__()

        self.giris_kanali = giris_kanali

        self.evrisim_katmanlari = nn.Sequential(

            nn.Conv2d(
                in_channels=giris_kanali,
                out_channels=16,
                kernel_size=3,
                stride=1,
                padding=1
            ),

            nn.ReLU(),

            nn.MaxPool2d(
                kernel_size=2,
                stride=2
            ),

            nn.Conv2d(
                in_channels=16,
                out_channels=32,
                kernel_size=3,
                stride=1,
                padding=1
            ),

            nn.ReLU(),

            nn.MaxPool2d(
                kernel_size=2,
                stride=2
            )
        )

        self.ozellik_katmani = nn.Sequential(

            nn.Flatten(),

            nn.Linear(32 * 8 * 8, 32),

            nn.ReLU()
        )

    def forward(self, x):

        x = self.evrisim_katmanlari(x)

        ozellikler = self.ozellik_katmani(x)

        return ozellikler


class TekGoruntuCNN(nn.Module):
    """
    Tek görüntü temsilini kullanarak
    ikili veya çok sınıflı tahmin üretir.
    """

    def __init__(
        self,
        giris_kanali,
        sinif_sayisi
    ):

        super().__init__()

        self.ozellik_cikarici = (
            CNNOzellikCikarici(giris_kanali)
        )

        self.siniflandirici = nn.Linear(
            32, sinif_sayisi
        )

    def ozellik_cikar(self, x):

        return self.ozellik_cikarici(x)

    def forward(
        self,
        x,
        ozellik_dondur=False
    ):

        ozellikler = self.ozellik_cikar(x)

        logits = self.siniflandirici(
            ozellikler
        )

        if ozellik_dondur:

            return logits, ozellikler

        return logits
