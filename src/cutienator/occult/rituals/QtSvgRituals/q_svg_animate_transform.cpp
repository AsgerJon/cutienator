//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvganimate_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvganimate_p.h>
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgAnimateTransform that Python can take functions over in. Every QSvgAnimateTransform
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgAnimateTransformCall0)(const void *, int *);
typedef int (*CuteQSvgAnimateTransformCall1)(const void *, int *);
typedef bool (*CuteQSvgAnimateTransformCall2)(const void *, int *);
typedef void (*CuteQSvgAnimateTransformCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgAnimateTransformCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgAnimateTransformCall5)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgAnimateTransformCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgAnimateTransformCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgAnimateTransformCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgAnimateTransformCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgAnimateTransformCall10)(const void *, int *);
typedef void (*CuteQSvgAnimateTransformCall11)(const void *, QSvgAbstractAnimatedProperty *, int *);
class CuteQSvgAnimateTransform : public QSvgAnimateTransform {
public:
  using QSvgAnimateTransform::QSvgAnimateTransform;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgAbstractAnimation13animationTypeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgAbstractAnimation8isActiveEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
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
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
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
    if (!std::strcmp(key, "_ZN21QSvgAbstractAnimation14appendPropertyEP28QSvgAbstractAnimatedProperty")) {
      taken[11] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgAnimateTransform::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall0 call = reinterpret_cast<CuteQSvgAnimateTransformCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgAnimateTransform::type();
  }

  //  AnimationType QSvgAnimateNode::animationType() const
  QSvgAbstractAnimation::AnimationType animationType() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall1 call = reinterpret_cast<CuteQSvgAnimateTransformCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgAbstractAnimation::AnimationType>(given);
    }
    return QSvgAnimateNode::animationType();
  }

  //  bool QSvgAnimateNode::isActive() const
  bool isActive() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall2 call = reinterpret_cast<CuteQSvgAnimateTransformCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgAnimateNode::isActive();
  }

  //  void QSvgAnimateNode::drawCommand(QPainter *p, QSvgExtraStates
  //      &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall3 call = reinterpret_cast<CuteQSvgAnimateTransformCall3>(taken[3]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgAnimateNode::drawCommand(p, states);
  }

  //  bool QSvgAnimateNode::shouldDrawNode(QPainter *p, QSvgExtraStates
  //      &states) const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall4 call = reinterpret_cast<CuteQSvgAnimateTransformCall4>(taken[4]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgAnimateNode::shouldDrawNode(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall5 call = reinterpret_cast<CuteQSvgAnimateTransformCall5>(taken[5]);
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
      CuteQSvgAnimateTransformCall6 call = reinterpret_cast<CuteQSvgAnimateTransformCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates &states)
  //      const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall7 call = reinterpret_cast<CuteQSvgAnimateTransformCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall8 call = reinterpret_cast<CuteQSvgAnimateTransformCall8>(taken[8]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedInternalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall9 call = reinterpret_cast<CuteQSvgAnimateTransformCall9>(taken[9]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall10 call = reinterpret_cast<CuteQSvgAnimateTransformCall10>(taken[10]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }

  //  void
  //      QSvgAbstractAnimation::appendProperty(QSvgAbstractAnimatedPropert
  //      y *property)
  void appendProperty(QSvgAbstractAnimatedProperty *property) override {
    if (taken[11]) {
      int handled = 0;
      CuteQSvgAnimateTransformCall11 call = reinterpret_cast<CuteQSvgAnimateTransformCall11>(taken[11]);
      call(this, property, &handled);
      if (handled) return;
    }
    QSvgAbstractAnimation::appendProperty(property);
  }
};

//  QSvgAnimateTransform::QSvgAnimateTransform()
extern "C" Q_DECL_EXPORT
QSvgAnimateTransform *ritual_ZN20QSvgAnimateTransformC1Ev() {
  return new CuteQSvgAnimateTransform();
}

//  QSvgAnimateTransform::QSvgAnimateTransform(QSvgNode *parent)
extern "C" Q_DECL_EXPORT
QSvgAnimateTransform *ritual_ZN20QSvgAnimateTransformC1EP8QSvgNode(
    QSvgNode *parent) {
  return new CuteQSvgAnimateTransform(parent);
}

//  QSvgAnimateTransform::~QSvgAnimateTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSvgAnimateTransformD1Ev(QSvgAnimateTransform *self) {
  delete self;
}

//  Type QSvgAnimateTransform::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK20QSvgAnimateTransform4typeEv(
    const QSvgAnimateTransform *self) {
  return self->type();
}

//  a Python function taken by a CuteQSvgAnimateTransform, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgAnimateTransform(
    QSvgAnimateTransform *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgAnimateTransform *>(self)->take(key, call);
}

//  Type QSvgAnimateTransform::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK20QSvgAnimateTransform4typeEv(
    const QSvgAnimateTransform *self) {
  return self->QSvgAnimateTransform::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgAnimateTransform, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgAnimateTransform() {
  return new QMetaType(QMetaType::fromType<QSvgAnimateTransform>());
}
