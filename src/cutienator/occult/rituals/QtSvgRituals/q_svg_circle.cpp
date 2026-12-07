//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgCircle that Python can take functions over in. Every QSvgCircle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgCircleCall0)(const void *, int *);
typedef bool (*CuteQSvgCircleCall1)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef void (*CuteQSvgCircleCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgCircleCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgCircleCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgCircleCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgCircleCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgCircleCall7)(const void *, int *);
typedef bool (*CuteQSvgCircleCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgCircle : public QSvgCircle {
public:
  using QSvgCircle::QSvgCircle;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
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
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgCircle::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgCircleCall0 call = reinterpret_cast<CuteQSvgCircleCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgCircle::type();
  }

  //  bool QSvgEllipse::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgCircleCall1 call = reinterpret_cast<CuteQSvgCircleCall1>(taken[1]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgEllipse::separateFillStroke(a0, a1);
  }

  //  void QSvgEllipse::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgCircleCall2 call = reinterpret_cast<CuteQSvgCircleCall2>(taken[2]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgEllipse::drawCommand(p, states);
  }

  //  QRectF QSvgEllipse::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgCircleCall3 call = reinterpret_cast<CuteQSvgCircleCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgEllipse::internalFastBounds(p, states);
  }

  //  QRectF QSvgEllipse::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgCircleCall4 call = reinterpret_cast<CuteQSvgCircleCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgEllipse::internalBounds(p, states);
  }

  //  QRectF QSvgEllipse::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgCircleCall5 call = reinterpret_cast<CuteQSvgCircleCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgEllipse::decoratedInternalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgCircleCall6 call = reinterpret_cast<CuteQSvgCircleCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgCircleCall7 call = reinterpret_cast<CuteQSvgCircleCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }

  //  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgCircleCall8 call = reinterpret_cast<CuteQSvgCircleCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgCircle::QSvgCircle(QSvgNode *parent, const QRectF &rect)
extern "C" Q_DECL_EXPORT
QSvgCircle *ritual_ZN10QSvgCircleC1EP8QSvgNodeRK6QRectF(
    QSvgNode *parent,
    const QRectF *rect) {
  return new CuteQSvgCircle(parent, *rect);
}

//  QSvgCircle::~QSvgCircle()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgCircleD1Ev(QSvgCircle *self) {
  delete self;
}

//  Type QSvgCircle::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK10QSvgCircle4typeEv(const QSvgCircle *self) {
  return self->type();
}

//  a Python function taken by a CuteQSvgCircle, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgCircle(QSvgCircle *self, const char *key, void *call) {
  return static_cast<CuteQSvgCircle *>(self)->take(key, call);
}

//  Type QSvgCircle::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK10QSvgCircle4typeEv(const QSvgCircle *self) {
  return self->QSvgCircle::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgCircle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgCircle() {
  return new QMetaType(QMetaType::fromType<QSvgCircle>());
}
