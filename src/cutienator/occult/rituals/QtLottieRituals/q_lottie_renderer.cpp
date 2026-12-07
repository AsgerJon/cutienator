//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottierenderer_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: included QtGui/qtransform.h before the
//  private header, whose line 91 uses QTransform without including it. Kept
//  as it is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#include <QtGui/qtransform.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottierenderer_p.h>
#include <QtLottie/private/qlottieprecomposition_p.h>
#include <QtLottie/private/qlottielayer_p.h>
#include <QtLottie/private/qlottieflatlayers_p.h>
#include <QtLottie/private/qlottietextlayer_p.h>
#include <QtLottie/private/qlottiegroup_p.h>
#include <QtLottie/private/qlottierect_p.h>
#include <QtLottie/private/qlottieellipse_p.h>
#include <QtLottie/private/qlottiepolystar_p.h>
#include <QtLottie/private/qlottieround_p.h>
#include <QtLottie/private/qlottiefill_p.h>
#include <QtLottie/private/qlottiegfill_p.h>
#include <QtLottie/private/qlottieimage_p.h>
#include <QtLottie/private/qlottiestroke_p.h>
#include <QtLottie/private/qlottiebasictransform_p.h>
#include <QtLottie/private/qlottieshapetransform_p.h>
#include <QtLottie/private/qlottiefreeformshape_p.h>
#include <QtLottie/private/qlottietrimpath_p.h>
#include <QtLottie/private/qlottiefilleffect_p.h>
#include <QtLottie/private/qlottierepeater_p.h>
#include <QtLottie/private/qlottiebase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>

//  A QLottieRenderer that Python can take functions over in. Every QLottieRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQLottieRendererCall0)(const void *, int *);
typedef void (*CuteQLottieRendererCall1)(const void *, int *);
typedef void (*CuteQLottieRendererCall2)(const void *, int, int *);
typedef int (*CuteQLottieRendererCall3)(const void *, int *);
typedef void (*CuteQLottieRendererCall4)(const void *, const QLottiePrecomposition *, int *);
typedef void (*CuteQLottieRendererCall5)(const void *, const QLottieLayer *, int *);
typedef void (*CuteQLottieRendererCall6)(const void *, const QLottieSolidLayer *, int *);
typedef void (*CuteQLottieRendererCall7)(const void *, const QLottieTextLayer *, int *);
typedef void (*CuteQLottieRendererCall8)(const void *, const QLottieGroup *, int *);
typedef void (*CuteQLottieRendererCall9)(const void *, const QLottieRect *, int *);
typedef void (*CuteQLottieRendererCall10)(const void *, const QLottieEllipse *, int *);
typedef void (*CuteQLottieRendererCall11)(const void *, const QLottiePolyStar *, int *);
typedef void (*CuteQLottieRendererCall12)(const void *, const QLottieRound *, int *);
typedef void (*CuteQLottieRendererCall13)(const void *, const QLottieFill *, int *);
typedef void (*CuteQLottieRendererCall14)(const void *, const QLottieGFill *, int *);
typedef void (*CuteQLottieRendererCall15)(const void *, const QLottieImage *, int *);
typedef void (*CuteQLottieRendererCall16)(const void *, const QLottieStroke *, int *);
typedef void (*CuteQLottieRendererCall17)(const void *, const QLottieBasicTransform *, int *);
typedef void (*CuteQLottieRendererCall18)(const void *, const QLottieShapeTransform *, int *);
typedef void (*CuteQLottieRendererCall19)(const void *, const QLottieFreeFormShape *, int *);
typedef void (*CuteQLottieRendererCall20)(const void *, const QLottieTrimPath *, int *);
typedef void (*CuteQLottieRendererCall21)(const void *, const QLottieFillEffect *, int *);
typedef void (*CuteQLottieRendererCall22)(const void *, const QLottieRepeater *, int *);
typedef void (*CuteQLottieRendererCall23)(const void *, const QList<QLottieBase *> *, int *);
typedef void (*CuteQLottieRendererCall24)(const void *, const QLottieLayer *, int *);
typedef void (*CuteQLottieRendererCall25)(const void *, const QLottieGroup *, int *);
class CuteQLottieRenderer : public QLottieRenderer {
public:
  using QLottieRenderer::QLottieRenderer;
  void *taken[26] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QLottieRenderer9saveStateEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer12restoreStateEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer16setTrimmingStateENS_13TrimmingStateE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QLottieRenderer13trimmingStateEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK21QLottiePrecomposition")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK12QLottieLayer")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK17QLottieSolidLayer")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK16QLottieTextLayer")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK12QLottieGroup")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK11QLottieRect")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK14QLottieEllipse")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK15QLottiePolyStar")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK12QLottieRound")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK11QLottieFill")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK12QLottieGFill")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK12QLottieImage")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK13QLottieStroke")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK21QLottieBasicTransform")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK21QLottieShapeTransform")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK20QLottieFreeFormShape")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK15QLottieTrimPath")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK17QLottieFillEffect")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6renderERK15QLottieRepeater")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer18renderPathElementsERK5QListIP11QLottieBaseE")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6finishERK12QLottieLayer")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QLottieRenderer6finishERK12QLottieGroup")) {
      taken[25] = call;
      return true;
    }
    return false;
  }

  //  void QLottieRenderer::saveState()
  void saveState() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall0 cuteCall = reinterpret_cast<CuteQLottieRendererCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::restoreState()
  void restoreState() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall1 cuteCall = reinterpret_cast<CuteQLottieRendererCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::setTrimmingState(TrimmingState state)
  void setTrimmingState(QLottieRenderer::TrimmingState state) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall2 cuteCall = reinterpret_cast<CuteQLottieRendererCall2>(taken[2]);
      cuteCall(this, static_cast<int>(state), &cuteHandled);
      if (cuteHandled) return;
    }
    QLottieRenderer::setTrimmingState(state);
  }

  //  TrimmingState QLottieRenderer::trimmingState() const
  QLottieRenderer::TrimmingState trimmingState() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall3 cuteCall = reinterpret_cast<CuteQLottieRendererCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QLottieRenderer::TrimmingState>(cuteGiven);
    }
    return QLottieRenderer::trimmingState();
  }

  //  void QLottieRenderer::render(const QLottiePrecomposition &precomp)
  void render(const QLottiePrecomposition &precomp) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall4 cuteCall = reinterpret_cast<CuteQLottieRendererCall4>(taken[4]);
      cuteCall(this, &precomp, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieLayer &layer)
  void render(const QLottieLayer &layer) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall5 cuteCall = reinterpret_cast<CuteQLottieRendererCall5>(taken[5]);
      cuteCall(this, &layer, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieSolidLayer &layer)
  void render(const QLottieSolidLayer &layer) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall6 cuteCall = reinterpret_cast<CuteQLottieRendererCall6>(taken[6]);
      cuteCall(this, &layer, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieTextLayer &a0)
  void render(const QLottieTextLayer &a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall7 cuteCall = reinterpret_cast<CuteQLottieRendererCall7>(taken[7]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLottieRenderer::render(a0);
  }

  //  void QLottieRenderer::render(const QLottieGroup &a0)
  void render(const QLottieGroup &a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall8 cuteCall = reinterpret_cast<CuteQLottieRendererCall8>(taken[8]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLottieRenderer::render(a0);
  }

  //  void QLottieRenderer::render(const QLottieRect &rect)
  void render(const QLottieRect &rect) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall9 cuteCall = reinterpret_cast<CuteQLottieRendererCall9>(taken[9]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieEllipse &ellipse)
  void render(const QLottieEllipse &ellipse) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall10 cuteCall = reinterpret_cast<CuteQLottieRendererCall10>(taken[10]);
      cuteCall(this, &ellipse, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottiePolyStar &star)
  void render(const QLottiePolyStar &star) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall11 cuteCall = reinterpret_cast<CuteQLottieRendererCall11>(taken[11]);
      cuteCall(this, &star, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieRound &round)
  void render(const QLottieRound &round) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall12 cuteCall = reinterpret_cast<CuteQLottieRendererCall12>(taken[12]);
      cuteCall(this, &round, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieFill &fill)
  void render(const QLottieFill &fill) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall13 cuteCall = reinterpret_cast<CuteQLottieRendererCall13>(taken[13]);
      cuteCall(this, &fill, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieGFill &fill)
  void render(const QLottieGFill &fill) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall14 cuteCall = reinterpret_cast<CuteQLottieRendererCall14>(taken[14]);
      cuteCall(this, &fill, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieImage &image)
  void render(const QLottieImage &image) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall15 cuteCall = reinterpret_cast<CuteQLottieRendererCall15>(taken[15]);
      cuteCall(this, &image, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieStroke &stroke)
  void render(const QLottieStroke &stroke) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall16 cuteCall = reinterpret_cast<CuteQLottieRendererCall16>(taken[16]);
      cuteCall(this, &stroke, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieBasicTransform &trans)
  void render(const QLottieBasicTransform &trans) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall17 cuteCall = reinterpret_cast<CuteQLottieRendererCall17>(taken[17]);
      cuteCall(this, &trans, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieShapeTransform &trans)
  void render(const QLottieShapeTransform &trans) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall18 cuteCall = reinterpret_cast<CuteQLottieRendererCall18>(taken[18]);
      cuteCall(this, &trans, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieFreeFormShape &shape)
  void render(const QLottieFreeFormShape &shape) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall19 cuteCall = reinterpret_cast<CuteQLottieRendererCall19>(taken[19]);
      cuteCall(this, &shape, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieTrimPath &trans)
  void render(const QLottieTrimPath &trans) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall20 cuteCall = reinterpret_cast<CuteQLottieRendererCall20>(taken[20]);
      cuteCall(this, &trans, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieFillEffect &effect)
  void render(const QLottieFillEffect &effect) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall21 cuteCall = reinterpret_cast<CuteQLottieRendererCall21>(taken[21]);
      cuteCall(this, &effect, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::render(const QLottieRepeater &repeater)
  void render(const QLottieRepeater &repeater) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall22 cuteCall = reinterpret_cast<CuteQLottieRendererCall22>(taken[22]);
      cuteCall(this, &repeater, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::renderPathElements(const QList<QLottieBase *>
  //      &pathElements)
  void renderPathElements(
      const QList<QLottieBase *> &pathElements) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall23 cuteCall = reinterpret_cast<CuteQLottieRendererCall23>(taken[23]);
      cuteCall(this, &pathElements, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QLottieRenderer::finish(const QLottieLayer &a0)
  void finish(const QLottieLayer &a0) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall24 cuteCall = reinterpret_cast<CuteQLottieRendererCall24>(taken[24]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLottieRenderer::finish(a0);
  }

  //  void QLottieRenderer::finish(const QLottieGroup &a0)
  void finish(const QLottieGroup &a0) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQLottieRendererCall25 cuteCall = reinterpret_cast<CuteQLottieRendererCall25>(taken[25]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLottieRenderer::finish(a0);
  }
};

//  QLottieRenderer::~QLottieRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRendererD1Ev(QLottieRenderer *self) {
  delete self;
}

//  void QLottieRenderer::saveState()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer9saveStateEv(QLottieRenderer *self) {
  self->saveState();
}

//  void QLottieRenderer::restoreState()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer12restoreStateEv(QLottieRenderer *self) {
  self->restoreState();
}

//  void QLottieRenderer::setTrimmingState(TrimmingState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer16setTrimmingStateENS_13TrimmingStateE(
    QLottieRenderer *self,
    QLottieRenderer::TrimmingState state) {
  self->setTrimmingState(state);
}

//  TrimmingState QLottieRenderer::trimmingState() const
extern "C" Q_DECL_EXPORT
QLottieRenderer::TrimmingState ritual_ZNK15QLottieRenderer13trimmingStateEv(
    const QLottieRenderer *self) {
  return self->trimmingState();
}

//  void QLottieRenderer::render(const QLottiePrecomposition &precomp)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK21QLottiePrecomposition(
    QLottieRenderer *self,
    const QLottiePrecomposition *precomp) {
  self->render(*precomp);
}

//  void QLottieRenderer::render(const QLottieLayer &layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK12QLottieLayer(
    QLottieRenderer *self,
    const QLottieLayer *layer) {
  self->render(*layer);
}

//  void QLottieRenderer::render(const QLottieSolidLayer &layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK17QLottieSolidLayer(
    QLottieRenderer *self,
    const QLottieSolidLayer *layer) {
  self->render(*layer);
}

//  void QLottieRenderer::render(const QLottieTextLayer &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK16QLottieTextLayer(
    QLottieRenderer *self,
    const QLottieTextLayer *a0) {
  self->render(*a0);
}

//  void QLottieRenderer::render(const QLottieGroup &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK12QLottieGroup(
    QLottieRenderer *self,
    const QLottieGroup *a0) {
  self->render(*a0);
}

//  void QLottieRenderer::render(const QLottieRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK11QLottieRect(
    QLottieRenderer *self,
    const QLottieRect *rect) {
  self->render(*rect);
}

//  void QLottieRenderer::render(const QLottieEllipse &ellipse)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK14QLottieEllipse(
    QLottieRenderer *self,
    const QLottieEllipse *ellipse) {
  self->render(*ellipse);
}

//  void QLottieRenderer::render(const QLottiePolyStar &star)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK15QLottiePolyStar(
    QLottieRenderer *self,
    const QLottiePolyStar *star) {
  self->render(*star);
}

//  void QLottieRenderer::render(const QLottieRound &round)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK12QLottieRound(
    QLottieRenderer *self,
    const QLottieRound *round) {
  self->render(*round);
}

//  void QLottieRenderer::render(const QLottieFill &fill)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK11QLottieFill(
    QLottieRenderer *self,
    const QLottieFill *fill) {
  self->render(*fill);
}

//  void QLottieRenderer::render(const QLottieGFill &fill)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK12QLottieGFill(
    QLottieRenderer *self,
    const QLottieGFill *fill) {
  self->render(*fill);
}

//  void QLottieRenderer::render(const QLottieImage &image)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK12QLottieImage(
    QLottieRenderer *self,
    const QLottieImage *image) {
  self->render(*image);
}

//  void QLottieRenderer::render(const QLottieStroke &stroke)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK13QLottieStroke(
    QLottieRenderer *self,
    const QLottieStroke *stroke) {
  self->render(*stroke);
}

//  void QLottieRenderer::render(const QLottieBasicTransform &trans)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK21QLottieBasicTransform(
    QLottieRenderer *self,
    const QLottieBasicTransform *trans) {
  self->render(*trans);
}

//  void QLottieRenderer::render(const QLottieShapeTransform &trans)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK21QLottieShapeTransform(
    QLottieRenderer *self,
    const QLottieShapeTransform *trans) {
  self->render(*trans);
}

//  void QLottieRenderer::render(const QLottieFreeFormShape &shape)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK20QLottieFreeFormShape(
    QLottieRenderer *self,
    const QLottieFreeFormShape *shape) {
  self->render(*shape);
}

//  void QLottieRenderer::render(const QLottieTrimPath &trans)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK15QLottieTrimPath(
    QLottieRenderer *self,
    const QLottieTrimPath *trans) {
  self->render(*trans);
}

//  void QLottieRenderer::render(const QLottieFillEffect &effect)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK17QLottieFillEffect(
    QLottieRenderer *self,
    const QLottieFillEffect *effect) {
  self->render(*effect);
}

//  void QLottieRenderer::render(const QLottieRepeater &repeater)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6renderERK15QLottieRepeater(
    QLottieRenderer *self,
    const QLottieRepeater *repeater) {
  self->render(*repeater);
}

//  void QLottieRenderer::renderPathElements(const QList<QLottieBase *>
//      &pathElements)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer18renderPathElementsERK5QListIP11QLottieBaseE(
    QLottieRenderer *self,
    const QList<QLottieBase *> *pathElements) {
  self->renderPathElements(*pathElements);
}

//  void QLottieRenderer::finish(const QLottieLayer &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6finishERK12QLottieLayer(
    QLottieRenderer *self,
    const QLottieLayer *a0) {
  self->finish(*a0);
}

//  void QLottieRenderer::finish(const QLottieGroup &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer6finishERK12QLottieGroup(
    QLottieRenderer *self,
    const QLottieGroup *a0) {
  self->finish(*a0);
}

//  void QLottieRenderer::saveTrimmingState()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer17saveTrimmingStateEv(QLottieRenderer *self) {
  self->saveTrimmingState();
}

//  void QLottieRenderer::restoreTrimmingState()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer20restoreTrimmingStateEv(
    QLottieRenderer *self) {
  self->restoreTrimmingState();
}

//  void QLottieRenderer::applyTransform(QTransform *xf, const
//      QLottieBasicTransform &lottieXf, bool isShapeTransform)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLottieRenderer14applyTransformEP10QTransformRK21QLottieBasicTransformb(
    QTransform *xf,
    const QLottieBasicTransform *lottieXf,
    bool isShapeTransform) {
  QLottieRenderer::applyTransform(xf, *lottieXf, isShapeTransform);
}

//  a Python function taken by a CuteQLottieRenderer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLottieRenderer(
    QLottieRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLottieRenderer *>(self)->take(key, call);
}

//  void QLottieRenderer::setTrimmingState(TrimmingState state)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QLottieRenderer16setTrimmingStateENS_13TrimmingStateE(
    QLottieRenderer *self,
    QLottieRenderer::TrimmingState state) {
  self->QLottieRenderer::setTrimmingState(state);
}

//  TrimmingState QLottieRenderer::trimmingState() const
extern "C" Q_DECL_EXPORT
QLottieRenderer::TrimmingState ritual_own_ZNK15QLottieRenderer13trimmingStateEv(
    const QLottieRenderer *self) {
  return self->QLottieRenderer::trimmingState();
}

//  void QLottieRenderer::render(const QLottieTextLayer &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QLottieRenderer6renderERK16QLottieTextLayer(
    QLottieRenderer *self,
    const QLottieTextLayer *a0) {
  self->QLottieRenderer::render(*a0);
}

//  void QLottieRenderer::render(const QLottieGroup &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QLottieRenderer6renderERK12QLottieGroup(
    QLottieRenderer *self,
    const QLottieGroup *a0) {
  self->QLottieRenderer::render(*a0);
}

//  void QLottieRenderer::finish(const QLottieLayer &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QLottieRenderer6finishERK12QLottieLayer(
    QLottieRenderer *self,
    const QLottieLayer *a0) {
  self->QLottieRenderer::finish(*a0);
}

//  void QLottieRenderer::finish(const QLottieGroup &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QLottieRenderer6finishERK12QLottieGroup(
    QLottieRenderer *self,
    const QLottieGroup *a0) {
  self->QLottieRenderer::finish(*a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member TrimmingState QLottieRenderer::m_trimmingState
extern "C" Q_DECL_EXPORT
QLottieRenderer::TrimmingState ritual_get_15QLottieRenderer15m_trimmingState(
    QLottieRenderer *self) {
  return self->m_trimmingState;
}

//  writes the data member TrimmingState QLottieRenderer::m_trimmingState
extern "C" Q_DECL_EXPORT
void ritual_set_15QLottieRenderer15m_trimmingState(
    QLottieRenderer *self,
    QLottieRenderer::TrimmingState value) {
  self->m_trimmingState = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieRenderer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieRenderer() {
  return new QMetaType(QMetaType::fromType<QLottieRenderer>());
}
