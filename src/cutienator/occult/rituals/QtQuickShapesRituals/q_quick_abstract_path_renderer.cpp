//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshape_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>
#include <QtGui/qcolor.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtransform_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickAbstractPathRenderer that Python can take functions over in. Every QQuickAbstractPathRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickAbstractPathRendererCall0)(const void *, int, bool *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall1)(const void *, bool, int *);
typedef void (*CuteQQuickAbstractPathRendererCall2)(const void *, void *, void *, int *);
typedef int (*CuteQQuickAbstractPathRendererCall3)(const void *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall4)(const void *, int, const QQuickPath *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall5)(const void *, int, const QPainterPath *, int, int *);
typedef void (*CuteQQuickAbstractPathRendererCall6)(const void *, int, const QColor *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall7)(const void *, int, qreal, int *);
typedef void (*CuteQQuickAbstractPathRendererCall8)(const void *, int, bool, int *);
typedef void (*CuteQQuickAbstractPathRendererCall9)(const void *, int, int, int, int *);
typedef void (*CuteQQuickAbstractPathRendererCall10)(const void *, int, int, int *);
typedef void (*CuteQQuickAbstractPathRendererCall11)(const void *, int, int, qreal, const QList<qreal> *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall12)(const void *, int, const QColor *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall13)(const void *, int, int, int *);
typedef void (*CuteQQuickAbstractPathRendererCall14)(const void *, int, QQuickShapeGradient *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall15)(const void *, int, QQuickShapeGradient *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall16)(const void *, int, QQuickItem *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall17)(const void *, int, const QSGTransform *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall18)(const void *, int, qreal, int *);
typedef void (*CuteQQuickAbstractPathRendererCall19)(const void *, QQuickWindow *, int *);
typedef void (*CuteQQuickAbstractPathRendererCall20)(const void *, int *);
class CuteQQuickAbstractPathRenderer : public QQuickAbstractPathRenderer {
public:
  using QQuickAbstractPathRenderer::QQuickAbstractPathRenderer;
  void *taken[21] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer9beginSyncEiPb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer7endSyncEb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer16setAsyncCallbackEPFvPvES0_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QQuickAbstractPathRenderer5flagsEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer7setPathEiPK10QQuickPath")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer14setStrokeColorEiRK6QColor")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer14setStrokeWidthEid")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer17setCosmeticStrokeEib")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer12setFillColorEiRK6QColor")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer15setFillGradientEiP19QQuickShapeGradient")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer17setStrokeGradientEiP19QQuickShapeGradient")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer22setFillTextureProviderEiP10QQuickItem")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer16setFillTransformEiRK12QSGTransform")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer21setTriangulationScaleEid")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer17handleSceneChangeEP12QQuickWindow")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QQuickAbstractPathRenderer10updateNodeEv")) {
      taken[20] = call;
      return true;
    }
    return false;
  }

  //  void QQuickAbstractPathRenderer::beginSync(int totalCount, bool
  //      *countChanged)
  void beginSync(int totalCount, bool *countChanged) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall0 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall0>(taken[0]);
      cuteCall(this, totalCount, countChanged, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::endSync(bool async)
  void endSync(bool async) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall1 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall1>(taken[1]);
      cuteCall(this, async, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setAsyncCallback(void (*)(void *)
  //      a0, void *a1)
  void setAsyncCallback(void (*a0)(void *), void *a1) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall2 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall2>(taken[2]);
      cuteCall(this, reinterpret_cast<void *>(a0), a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickAbstractPathRenderer::setAsyncCallback(a0, a1);
  }

  //  Flags QQuickAbstractPathRenderer::flags() const
  QQuickAbstractPathRenderer::Flags flags() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall3 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QQuickAbstractPathRenderer::Flag>::fromInt(cuteGiven);
    }
    return QQuickAbstractPathRenderer::flags();
  }

  //  void QQuickAbstractPathRenderer::setPath(int index, const QQuickPath
  //      *path)
  void setPath(int index, const QQuickPath *path) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall4 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall4>(taken[4]);
      cuteCall(this, index, path, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickAbstractPathRenderer::setPath(index, path);
  }

  //  void QQuickAbstractPathRenderer::setPath(int index, const
  //      QPainterPath &path, QQuickShapePath::PathHints pathHints)
  void setPath(
      int index,
      const QPainterPath &path,
      QQuickShapePath::PathHints pathHints) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall5 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall5>(taken[5]);
      cuteCall(this, index, &path, static_cast<int>(pathHints.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setStrokeColor(int index, const
  //      QColor &color)
  void setStrokeColor(int index, const QColor &color) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall6 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall6>(taken[6]);
      cuteCall(this, index, &color, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setStrokeWidth(int index, qreal w)
  void setStrokeWidth(int index, qreal w) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall7 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall7>(taken[7]);
      cuteCall(this, index, w, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setCosmeticStroke(int index, bool c)
  void setCosmeticStroke(int index, bool c) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall8 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall8>(taken[8]);
      cuteCall(this, index, c, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setJoinStyle(int index,
  //      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
  void setJoinStyle(
      int index,
      QQuickShapePath::JoinStyle joinStyle,
      int miterLimit) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall9 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall9>(taken[9]);
      cuteCall(this, index, static_cast<int>(joinStyle), miterLimit, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setCapStyle(int index,
  //      QQuickShapePath::CapStyle capStyle)
  void setCapStyle(int index, QQuickShapePath::CapStyle capStyle) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall10 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall10>(taken[10]);
      cuteCall(this, index, static_cast<int>(capStyle), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setStrokeStyle(int index,
  //      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
  //      QList<qreal> &dashPattern)
  void setStrokeStyle(
      int index,
      QQuickShapePath::StrokeStyle strokeStyle,
      qreal dashOffset,
      const QList<qreal> &dashPattern) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall11 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall11>(taken[11]);
      cuteCall(this, index, static_cast<int>(strokeStyle), dashOffset, &dashPattern, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setFillColor(int index, const QColor
  //      &color)
  void setFillColor(int index, const QColor &color) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall12 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall12>(taken[12]);
      cuteCall(this, index, &color, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setFillRule(int index,
  //      QQuickShapePath::FillRule fillRule)
  void setFillRule(int index, QQuickShapePath::FillRule fillRule) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall13 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall13>(taken[13]);
      cuteCall(this, index, static_cast<int>(fillRule), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setFillGradient(int index,
  //      QQuickShapeGradient *gradient)
  void setFillGradient(int index, QQuickShapeGradient *gradient) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall14 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall14>(taken[14]);
      cuteCall(this, index, gradient, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setStrokeGradient(int index,
  //      QQuickShapeGradient *gradient)
  void setStrokeGradient(int index, QQuickShapeGradient *gradient) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall15 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall15>(taken[15]);
      cuteCall(this, index, gradient, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setFillTextureProvider(int index,
  //      QQuickItem *textureProviderItem)
  void setFillTextureProvider(
      int index,
      QQuickItem *textureProviderItem) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall16 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall16>(taken[16]);
      cuteCall(this, index, textureProviderItem, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setFillTransform(int index, const
  //      QSGTransform &transform)
  void setFillTransform(int index, const QSGTransform &transform) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall17 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall17>(taken[17]);
      cuteCall(this, index, &transform, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::setTriangulationScale(int a0, qreal
  //      a1)
  void setTriangulationScale(int a0, qreal a1) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall18 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall18>(taken[18]);
      cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickAbstractPathRenderer::setTriangulationScale(a0, a1);
  }

  //  void QQuickAbstractPathRenderer::handleSceneChange(QQuickWindow
  //      *window)
  void handleSceneChange(QQuickWindow *window) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall19 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall19>(taken[19]);
      cuteCall(this, window, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQuickAbstractPathRenderer::updateNode()
  void updateNode() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickAbstractPathRendererCall20 cuteCall = reinterpret_cast<CuteQQuickAbstractPathRendererCall20>(taken[20]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QQuickAbstractPathRenderer::~QQuickAbstractPathRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRendererD1Ev(
    QQuickAbstractPathRenderer *self) {
  delete self;
}

//  void QQuickAbstractPathRenderer::beginSync(int totalCount, bool
//      *countChanged)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer9beginSyncEiPb(
    QQuickAbstractPathRenderer *self,
    int totalCount,
    bool *countChanged) {
  self->beginSync(totalCount, countChanged);
}

//  void QQuickAbstractPathRenderer::endSync(bool async)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer7endSyncEb(
    QQuickAbstractPathRenderer *self,
    bool async) {
  self->endSync(async);
}

//  void QQuickAbstractPathRenderer::setAsyncCallback(void (*)(void *) a0,
//      void *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer16setAsyncCallbackEPFvPvES0_(
    QQuickAbstractPathRenderer *self,
    void *a0,
    void *a1) {
  self->setAsyncCallback(reinterpret_cast<void (*)(void *)>(a0), a1);
}

//  Flags QQuickAbstractPathRenderer::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QQuickAbstractPathRenderer5flagsEv(
    const QQuickAbstractPathRenderer *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QQuickAbstractPathRenderer::setPath(int index, const QQuickPath
//      *path)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer7setPathEiPK10QQuickPath(
    QQuickAbstractPathRenderer *self,
    int index,
    const QQuickPath *path) {
  self->setPath(index, path);
}

//  void QQuickAbstractPathRenderer::setPath(int index, const QPainterPath
//      &path, QQuickShapePath::PathHints pathHints)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer7setPathEiRK12QPainterPath6QFlagsIN15QQuickShapePath8PathHintEE(
    QQuickAbstractPathRenderer *self,
    int index,
    const QPainterPath *path,
    int pathHints) {
  self->setPath(
      index,
      *path,
      QFlags<QQuickShapePath::PathHint>::fromInt(pathHints));
}

//  void QQuickAbstractPathRenderer::setStrokeColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer14setStrokeColorEiRK6QColor(
    QQuickAbstractPathRenderer *self,
    int index,
    const QColor *color) {
  self->setStrokeColor(index, *color);
}

//  void QQuickAbstractPathRenderer::setStrokeWidth(int index, qreal w)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer14setStrokeWidthEid(
    QQuickAbstractPathRenderer *self,
    int index,
    qreal w) {
  self->setStrokeWidth(index, w);
}

//  void QQuickAbstractPathRenderer::setCosmeticStroke(int index, bool c)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer17setCosmeticStrokeEib(
    QQuickAbstractPathRenderer *self,
    int index,
    bool c) {
  self->setCosmeticStroke(index, c);
}

//  void QQuickAbstractPathRenderer::setJoinStyle(int index,
//      QQuickShapePath::JoinStyle joinStyle, int miterLimit)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer12setJoinStyleEiN15QQuickShapePath9JoinStyleEi(
    QQuickAbstractPathRenderer *self,
    int index,
    QQuickShapePath::JoinStyle joinStyle,
    int miterLimit) {
  self->setJoinStyle(index, joinStyle, miterLimit);
}

//  void QQuickAbstractPathRenderer::setCapStyle(int index,
//      QQuickShapePath::CapStyle capStyle)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer11setCapStyleEiN15QQuickShapePath8CapStyleE(
    QQuickAbstractPathRenderer *self,
    int index,
    QQuickShapePath::CapStyle capStyle) {
  self->setCapStyle(index, capStyle);
}

//  void QQuickAbstractPathRenderer::setStrokeStyle(int index,
//      QQuickShapePath::StrokeStyle strokeStyle, qreal dashOffset, const
//      QList<qreal> &dashPattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer14setStrokeStyleEiN15QQuickShapePath11StrokeStyleEdRK5QListIdE(
    QQuickAbstractPathRenderer *self,
    int index,
    QQuickShapePath::StrokeStyle strokeStyle,
    qreal dashOffset,
    const QList<qreal> *dashPattern) {
  self->setStrokeStyle(index, strokeStyle, dashOffset, *dashPattern);
}

//  void QQuickAbstractPathRenderer::setFillColor(int index, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer12setFillColorEiRK6QColor(
    QQuickAbstractPathRenderer *self,
    int index,
    const QColor *color) {
  self->setFillColor(index, *color);
}

//  void QQuickAbstractPathRenderer::setFillRule(int index,
//      QQuickShapePath::FillRule fillRule)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer11setFillRuleEiN15QQuickShapePath8FillRuleE(
    QQuickAbstractPathRenderer *self,
    int index,
    QQuickShapePath::FillRule fillRule) {
  self->setFillRule(index, fillRule);
}

//  void QQuickAbstractPathRenderer::setFillGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer15setFillGradientEiP19QQuickShapeGradient(
    QQuickAbstractPathRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->setFillGradient(index, gradient);
}

//  void QQuickAbstractPathRenderer::setStrokeGradient(int index,
//      QQuickShapeGradient *gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer17setStrokeGradientEiP19QQuickShapeGradient(
    QQuickAbstractPathRenderer *self,
    int index,
    QQuickShapeGradient *gradient) {
  self->setStrokeGradient(index, gradient);
}

//  void QQuickAbstractPathRenderer::setFillTextureProvider(int index,
//      QQuickItem *textureProviderItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer22setFillTextureProviderEiP10QQuickItem(
    QQuickAbstractPathRenderer *self,
    int index,
    QQuickItem *textureProviderItem) {
  self->setFillTextureProvider(index, textureProviderItem);
}

//  void QQuickAbstractPathRenderer::setFillTransform(int index, const
//      QSGTransform &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer16setFillTransformEiRK12QSGTransform(
    QQuickAbstractPathRenderer *self,
    int index,
    const QSGTransform *transform) {
  self->setFillTransform(index, *transform);
}

//  void QQuickAbstractPathRenderer::setTriangulationScale(int a0, qreal a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer21setTriangulationScaleEid(
    QQuickAbstractPathRenderer *self,
    int a0,
    qreal a1) {
  self->setTriangulationScale(a0, a1);
}

//  void QQuickAbstractPathRenderer::handleSceneChange(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer17handleSceneChangeEP12QQuickWindow(
    QQuickAbstractPathRenderer *self,
    QQuickWindow *window) {
  self->handleSceneChange(window);
}

//  void QQuickAbstractPathRenderer::updateNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickAbstractPathRenderer10updateNodeEv(
    QQuickAbstractPathRenderer *self) {
  self->updateNode();
}

//  a Python function taken by a CuteQQuickAbstractPathRenderer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAbstractPathRenderer(
    QQuickAbstractPathRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAbstractPathRenderer *>(self)->take(key, call);
}

//  Flags QQuickAbstractPathRenderer::flags() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK26QQuickAbstractPathRenderer5flagsEv(
    const QQuickAbstractPathRenderer *self) {
  return static_cast<int>(self->QQuickAbstractPathRenderer::flags().toInt());
}

//  void QQuickAbstractPathRenderer::setPath(int index, const QQuickPath
//      *path)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickAbstractPathRenderer7setPathEiPK10QQuickPath(
    QQuickAbstractPathRenderer *self,
    int index,
    const QQuickPath *path) {
  self->QQuickAbstractPathRenderer::setPath(index, path);
}

//  void QQuickAbstractPathRenderer::setTriangulationScale(int a0, qreal a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickAbstractPathRenderer21setTriangulationScaleEid(
    QQuickAbstractPathRenderer *self,
    int a0,
    qreal a1) {
  self->QQuickAbstractPathRenderer::setTriangulationScale(a0, a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QQuickAbstractPathRenderer::QQuickAbstractPathRenderer()
extern "C" Q_DECL_EXPORT
QQuickAbstractPathRenderer *ritual_ZN26QQuickAbstractPathRendererC1Ev() {
  return new CuteQQuickAbstractPathRenderer();
}

//  void QQuickAbstractPathRenderer::setAsyncCallback(void (*)(void *) a0,
//      void *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QQuickAbstractPathRenderer16setAsyncCallbackEPFvPvES0_(
    QQuickAbstractPathRenderer *self,
    void *a0,
    void *a1) {
  self->QQuickAbstractPathRenderer::setAsyncCallback(
      reinterpret_cast<void (*)(void *)>(a0),
      a1);
}

//  the QMetaType of QQuickAbstractPathRenderer, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickAbstractPathRenderer() {
  return new QMetaType(QMetaType::fromType<QQuickAbstractPathRenderer>());
}
