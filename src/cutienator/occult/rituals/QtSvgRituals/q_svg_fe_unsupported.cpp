//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgfilter_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/6.12.0/QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvgfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvghelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QSvgFeUnsupported that Python can take functions over in. Every QSvgFeUnsupported
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeUnsupportedCall0)(const void *, int *);
typedef void (*CuteQSvgFeUnsupportedCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall5)(const void *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall7)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeUnsupportedCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeUnsupportedCall9)(const void *, int *);
class CuteQSvgFeUnsupported : public QSvgFeUnsupported {
public:
  using QSvgFeUnsupported::QSvgFeUnsupported;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[9] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgFeUnsupported::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall0 call = reinterpret_cast<CuteQSvgFeUnsupportedCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgFeUnsupported::type();
  }

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall1 call = reinterpret_cast<CuteQSvgFeUnsupportedCall1>(taken[1]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgFeFilterPrimitive::drawCommand(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0,
  //      QSvgExtraStates &a1) const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall2 call = reinterpret_cast<CuteQSvgFeUnsupportedCall2>(taken[2]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgFeFilterPrimitive::shouldDrawNode(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalFastBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalFastBounds(
      QPainter *a0,
      QSvgExtraStates &a1) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall3 call = reinterpret_cast<CuteQSvgFeUnsupportedCall3>(taken[3]);
      const QRectF * given = call(this, a0, &a1, &handled);
      if (handled && given) return *given;
    }
    return QSvgFeFilterPrimitive::internalFastBounds(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalBounds(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall4 call = reinterpret_cast<CuteQSvgFeUnsupportedCall4>(taken[4]);
      const QRectF * given = call(this, a0, &a1, &handled);
      if (handled && given) return *given;
    }
    return QSvgFeFilterPrimitive::internalBounds(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall5 call = reinterpret_cast<CuteQSvgFeUnsupportedCall5>(taken[5]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgFeFilterPrimitive::requiresSourceAlpha();
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall6 call = reinterpret_cast<CuteQSvgFeUnsupportedCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::decoratedInternalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall7 call = reinterpret_cast<CuteQSvgFeUnsupportedCall7>(taken[7]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall8 call = reinterpret_cast<CuteQSvgFeUnsupportedCall8>(taken[8]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQSvgFeUnsupportedCall9 call = reinterpret_cast<CuteQSvgFeUnsupportedCall9>(taken[9]);
      bool given = call(this, &handled);
      if (handled) return given;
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
