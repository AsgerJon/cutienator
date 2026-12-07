//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgfilter_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvghelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QSvgFeUnsupported that Python can take functions over in. Every QSvgFeUnsupported
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeUnsupportedCall0)(const void *, int *);
typedef const QImage * (*CuteQSvgFeUnsupportedCall1)(const void *, const QMap<QString, QImage> *, QPainter *, const QRectF *, const QRectF *, int, int, int *);
typedef void (*CuteQSvgFeUnsupportedCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall6)(const void *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall8)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall10)(const void *, int *);
class CuteQSvgFeUnsupported : public QSvgFeUnsupported {
public:
  using QSvgFeUnsupported::QSvgFeUnsupported;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[10] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgFeUnsupported::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall0 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSvgNode::Type>(cuteGiven);
    }
    return QSvgFeUnsupported::type();
  }

  //  QImage QSvgFeUnsupported::apply(const QMap<QString, QImage> &sources,
  //      QPainter *p, const QRectF &itemBounds, const QRectF
  //      &filterBounds, QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes
  //      filterUnits) const
  QImage apply(
      const QMap<QString, QImage> &sources,
      QPainter *p,
      const QRectF &itemBounds,
      const QRectF &filterBounds,
      QtSvg::UnitTypes primitiveUnits,
      QtSvg::UnitTypes filterUnits) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall1 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall1>(taken[1]);
      const QImage * cuteGiven = cuteCall(this, &sources, p, &itemBounds, &filterBounds, static_cast<int>(primitiveUnits), static_cast<int>(filterUnits), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeUnsupported::apply(sources, p, itemBounds, filterBounds, primitiveUnits, filterUnits);
  }

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall2 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall2>(taken[2]);
      cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QSvgFeFilterPrimitive::drawCommand(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0,
  //      QSvgExtraStates &a1) const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall3 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgFeFilterPrimitive::shouldDrawNode(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalFastBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalFastBounds(
      QPainter *a0,
      QSvgExtraStates &a1) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall4 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall4>(taken[4]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalFastBounds(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalBounds(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall5 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall5>(taken[5]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalBounds(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall6 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgFeFilterPrimitive::requiresSourceAlpha();
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall7 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall7>(taken[7]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgStructureNode::decoratedInternalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall8 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall9 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall9>(taken[9]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSvgFeUnsupportedCall10 cuteCall = reinterpret_cast<CuteQSvgFeUnsupportedCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeUnsupported::QSvgFeUnsupported(QSvgNode *parent, const QString
//      &input, const QString &result, const QSvgRectF &rect)
extern "C" Q_DECL_EXPORT
QSvgFeUnsupported *ritual_ZN17QSvgFeUnsupportedC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectF(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect) {
  return new CuteQSvgFeUnsupported(parent, *input, *result, *rect);
}

//  QSvgFeUnsupported::~QSvgFeUnsupported()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgFeUnsupportedD1Ev(QSvgFeUnsupported *self) {
  delete self;
}

//  Type QSvgFeUnsupported::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK17QSvgFeUnsupported4typeEv(
    const QSvgFeUnsupported *self) {
  return self->type();
}

//  QImage QSvgFeUnsupported::apply(const QMap<QString, QImage> &sources,
//      QPainter *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK17QSvgFeUnsupported5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeUnsupported *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->apply(
          *sources,
          p,
          *itemBounds,
          *filterBounds,
          primitiveUnits,
          filterUnits));
}

//  a Python function taken by a CuteQSvgFeUnsupported, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeUnsupported(
    QSvgFeUnsupported *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeUnsupported *>(self)->take(key, call);
}

//  Type QSvgFeUnsupported::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK17QSvgFeUnsupported4typeEv(
    const QSvgFeUnsupported *self) {
  return self->QSvgFeUnsupported::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QImage QSvgFeUnsupported::apply(const QMap<QString, QImage> &sources,
//      QPainter *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZNK17QSvgFeUnsupported5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeUnsupported *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->QSvgFeUnsupported::apply(
          *sources,
          p,
          *itemBounds,
          *filterBounds,
          primitiveUnits,
          filterUnits));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgFeUnsupported, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFeUnsupported() {
  return new QMetaType(QMetaType::fromType<QSvgFeUnsupported>());
}
