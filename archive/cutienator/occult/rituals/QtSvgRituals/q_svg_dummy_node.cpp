//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgDummyNode that Python can take functions over in. Every QSvgDummyNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgDummyNodeCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgDummyNodeCall1)(const void *, int *);
typedef bool (*CuteQSvgDummyNodeCall2)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgDummyNodeCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgDummyNodeCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgDummyNodeCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgDummyNodeCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgDummyNodeCall7)(const void *, int *);
typedef bool (*CuteQSvgDummyNodeCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgDummyNode : public QSvgDummyNode {
public:
  using QSvgDummyNode::QSvgDummyNode;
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
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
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

  //  void QSvgDummyNode::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgDummyNodeCall0 call = reinterpret_cast<CuteQSvgDummyNodeCall0>(taken[0]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgDummyNode::drawCommand(a0, a1);
  }

  //  Type QSvgDummyNode::type() const
  QSvgNode::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgDummyNodeCall1 call = reinterpret_cast<CuteQSvgDummyNodeCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgDummyNode::type();
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgDummyNodeCall2 call = reinterpret_cast<CuteQSvgDummyNodeCall2>(taken[2]);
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
    if (taken[3]) {
      int handled = 0;
      CuteQSvgDummyNodeCall3 call = reinterpret_cast<CuteQSvgDummyNodeCall3>(taken[3]);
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
    if (taken[4]) {
      int handled = 0;
      CuteQSvgDummyNodeCall4 call = reinterpret_cast<CuteQSvgDummyNodeCall4>(taken[4]);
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
    if (taken[5]) {
      int handled = 0;
      CuteQSvgDummyNodeCall5 call = reinterpret_cast<CuteQSvgDummyNodeCall5>(taken[5]);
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
    if (taken[6]) {
      int handled = 0;
      CuteQSvgDummyNodeCall6 call = reinterpret_cast<CuteQSvgDummyNodeCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgDummyNodeCall7 call = reinterpret_cast<CuteQSvgDummyNodeCall7>(taken[7]);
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
      CuteQSvgDummyNodeCall8 call = reinterpret_cast<CuteQSvgDummyNodeCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgDummyNode::~QSvgDummyNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgDummyNodeD1Ev(QSvgDummyNode *self) {
  delete self;
}

//  void QSvgDummyNode::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgDummyNode11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgDummyNode *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  Type QSvgDummyNode::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK13QSvgDummyNode4typeEv(const QSvgDummyNode *self) {
  return self->type();
}

//  a Python function taken by a CuteQSvgDummyNode, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgDummyNode(
    QSvgDummyNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgDummyNode *>(self)->take(key, call);
}

//  Type QSvgDummyNode::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK13QSvgDummyNode4typeEv(
    const QSvgDummyNode *self) {
  return self->QSvgDummyNode::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgDummyNode::QSvgDummyNode()
extern "C" Q_DECL_EXPORT
QSvgDummyNode *ritual_ZN13QSvgDummyNodeC1Ev() {
  return new CuteQSvgDummyNode();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgDummyNode::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSvgDummyNode11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgDummyNode *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgDummyNode::drawCommand(a0, *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgDummyNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgDummyNode() {
  return new QMetaType(QMetaType::fromType<QSvgDummyNode>());
}
