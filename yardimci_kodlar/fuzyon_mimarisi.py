
import torch
import torch.nn as nn


class OzellikFuzyonModeli(nn.Module):

    def __init__(
        self,
        yontem,
        sinif_sayisi,
        kol_sayisi=3,
        ozellik_boyutu=32
    ):

        super().__init__()

        if yontem not in [
            "Concatenation",
            "Equal_Weight",
            "Adaptive"
        ]:
            raise ValueError("Geçersiz füzyon yöntemi.")

        if kol_sayisi not in [2, 3]:
            raise ValueError("Kol sayısı 2 veya 3 olmalıdır.")

        self.yontem = yontem
        self.sinif_sayisi = sinif_sayisi
        self.kol_sayisi = kol_sayisi
        self.ozellik_boyutu = ozellik_boyutu

        self.giris_boyutu = (
            kol_sayisi * ozellik_boyutu
        )

        # ----------------------------------------------------
        # Yöntem 1: Concatenation Fusion
        # ----------------------------------------------------

        if yontem == "Concatenation":

            self.fuzyon_cikis_boyutu = (
                self.giris_boyutu
            )

        # ----------------------------------------------------
        # Yöntem 2: Equal Weight Fusion
        # ----------------------------------------------------

        elif yontem == "Equal_Weight":

            self.fuzyon_cikis_boyutu = (
                ozellik_boyutu
            )

        # ----------------------------------------------------
        # Yöntem 3: Adaptive Fusion
        # ----------------------------------------------------

        else:

            self.fuzyon_cikis_boyutu = (
                ozellik_boyutu
            )

            self.agirlik_agi = nn.Sequential(

                nn.Linear(
                    self.giris_boyutu,
                    32
                ),

                nn.ReLU(),

                nn.Linear(
                    32,
                    kol_sayisi
                ),

                nn.Softmax(dim=1)
            )

        # Tüm yöntemlerde aynı sınıflandırıcı türü.
        self.siniflandirici = nn.Linear(

            self.fuzyon_cikis_boyutu,

            sinif_sayisi
        )

    def forward(self, x, detay_dondur=False):

        # Girdi: [Batch, Kol, Özellik]
        # Üç kol için: [Batch, 3, 32]

        if x.ndim != 3:
            raise ValueError("Girdi üç boyutlu olmalıdır.")

        if x.shape[1:] != (
            self.kol_sayisi,
            self.ozellik_boyutu
        ):
            raise ValueError("Girdi boyutları uyuşmuyor.")

        batch_size = x.shape[0]

        agirliklar = None

        # ----------------------------------------------------
        # Concatenation Fusion
        # ----------------------------------------------------

        if self.yontem == "Concatenation":

            birlesik_ozellik = x.reshape(
                batch_size,
                self.giris_boyutu
            )

        # ----------------------------------------------------
        # Equal Weight Fusion
        # ----------------------------------------------------

        elif self.yontem == "Equal_Weight":

            agirliklar = x.new_full(

                (batch_size, self.kol_sayisi),

                1.0 / self.kol_sayisi
            )

            birlesik_ozellik = torch.sum(

                x * agirliklar.unsqueeze(-1),

                dim=1
            )

        # ----------------------------------------------------
        # Adaptive Fusion
        # ----------------------------------------------------

        else:

            agirlik_girdisi = x.reshape(
                batch_size,
                self.giris_boyutu
            )

            agirliklar = self.agirlik_agi(
                agirlik_girdisi
            )

            birlesik_ozellik = torch.sum(

                x * agirliklar.unsqueeze(-1),

                dim=1
            )

        # CrossEntropyLoss için ham logits.
        logits = self.siniflandirici(
            birlesik_ozellik
        )

        if detay_dondur:

            return (
                logits,
                birlesik_ozellik,
                agirliklar
            )

        return logits
