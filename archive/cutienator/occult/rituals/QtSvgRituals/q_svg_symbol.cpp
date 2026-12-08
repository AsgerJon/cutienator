//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstructure_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgSymbol that Python can take functions over in. Every QSvgSymbol
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgSymbolCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgSymbolCall1)(const void *, int *);
typedef const QRectF * (*CuteQSvgSymbolCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSymbolCall3)(const void *, int *);
typedef const QRectF * (*CuteQSvgSymbolCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSymbolCall5)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgSymbolCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgSymbolCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSymbolCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgSymbol : public QSvgSymbol {
public:
  using QSvgSymbol::QSvgSymbol;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void QSvgSymbol::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgSymbolCall0 call = reinterpret_cast<CuteQSvgSymbolCall0>(taken[0]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgSymbol::drawCommand(p, states);
  }

  //  Type QSvgSymbol::type() const
  QSvgNode::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgSymbolCall1 call = reinterpret_cast<CuteQSvgSymbolCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgSymbol::type();
  }

  //  QRectF QSvgSymbolLike::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgSymbolCall2 call = reinterpret_cast<CuteQSvgSymbolCall2>(taken[2]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgSymbolLike::decoratedInternalBounds(p, states);
  }

  //  bool QSvgSymbolLike::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgSymbolCall3 call = reinterpret_cast<CuteQSvgSymbolCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgSymbolLike::requiresGroupRendering();
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgSymbolCall4 call = reinterpret_cast<CuteQSvgSymbolCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::internalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgSymbolCall5 call = reinterpret_cast<CuteQSvgSymbolCall5>(taken[5]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgSymbolCall6 call = reinterpret_cast<CuteQSvgSymbolCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgSymbolCall7 call = reinterpret_cast<CuteQSvgSymbolCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgSymbolCall8 call = reinterpret_cast<CuteQSvgSymbolCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgSymbol::QSvgSymbol(QSvgNode *parent, QRectF bounds, QRectF viewBox,
//      QPointF refP, QSvgSymbolLike::PreserveAspectRatios pAspectRatios,
//      QSvgSymbolLike::Overflow overflow)
extern "C" Q_DECL_EXPORT
QSvgSymbol *ritual_ZN10QSvgSymbolC1EP8QSvgNode6QRectFS2_7QPointF6QFlagsIN14QSvgSymbolLike19PreserveAspectRatioEENS5_8OverflowE(
    QSvgNode *parent,
    const QRectF *bounds,
    const QRectF *viewBox,
    const QPointF *refP,
    int pAspectRatios,
    QSvgSymbolLike::Overflow overflow) {
  return new CuteQSvgSymbol(
      parent,
      *bounds,
      *viewBox,
      *refP,
      QFlags<QSvgSymbolLike::PreserveAspectRatio>::fromInt(pAspectRatios),
      overflow);
}

//  QSvgSymbol::~QSvgSymbol()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgSymbolD1Ev(QSvgSymbol *self) {
  delete self;
}

//  void QSvgSymbol::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgSymbol11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgSymbol *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgSymbol::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK10QSvgSymbol4typeEv(const QSvgSymbol *self) {
  return self->type();
}

//  a Python function taken by a CuteQSvgSymbol, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgSymbol(QSvgSymbol *self, const char *key, void *call) {
  return static_cast<CuteQSvgSymbol *>(self)->take(key, call);
}

//  Type QSvgSymbol::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK10QSvgSymbol4typeEv(const QSvgSymbol *self) {
  return self->QSvgSymbol::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgSymbol::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSvgSymbol11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgSymbol *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgSymbol::drawCommand(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgSymbol, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgSymbol() {
  return new QMetaType(QMetaType::fromType<QSvgSymbol>());
}
