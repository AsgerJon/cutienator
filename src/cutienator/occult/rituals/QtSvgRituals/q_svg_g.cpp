//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstructure_p.h>
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgG that Python can take functions over in. Every QSvgG
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgGCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgGCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgGCall2)(const void *, int *);
typedef bool (*CuteQSvgGCall3)(const void *, int *);
typedef const QRectF * (*CuteQSvgGCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgGCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgGCall6)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgGCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgGCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgG : public QSvgG {
public:
  using QSvgG::QSvgG;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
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
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void QSvgG::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgGCall0 call = reinterpret_cast<CuteQSvgGCall0>(taken[0]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgG::drawCommand(a0, a1);
  }

  //  bool QSvgG::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgGCall1 call = reinterpret_cast<CuteQSvgGCall1>(taken[1]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgG::shouldDrawNode(p, states);
  }

  //  Type QSvgG::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgGCall2 call = reinterpret_cast<CuteQSvgGCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgG::type();
  }

  //  bool QSvgG::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgGCall3 call = reinterpret_cast<CuteQSvgGCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgG::requiresGroupRendering();
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgGCall4 call = reinterpret_cast<CuteQSvgGCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::internalBounds(p, states);
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgGCall5 call = reinterpret_cast<CuteQSvgGCall5>(taken[5]);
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
    if (taken[6]) {
      int handled = 0;
      CuteQSvgGCall6 call = reinterpret_cast<CuteQSvgGCall6>(taken[6]);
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
    if (taken[7]) {
      int handled = 0;
      CuteQSvgGCall7 call = reinterpret_cast<CuteQSvgGCall7>(taken[7]);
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
    if (taken[8]) {
      int handled = 0;
      CuteQSvgGCall8 call = reinterpret_cast<CuteQSvgGCall8>(taken[8]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }
};

//  QSvgG::QSvgG(QSvgNode *parent)
extern "C" Q_DECL_EXPORT
QSvgG *ritual_ZN5QSvgGC1EP8QSvgNode(QSvgNode *parent) {
  return new CuteQSvgG(parent);
}

//  QSvgG::~QSvgG()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSvgGD1Ev(QSvgG *self) {
  delete self;
}

//  void QSvgG::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSvgG11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgG *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  bool QSvgG::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSvgG14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgG *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->shouldDrawNode(p, *states);
}

//  Type QSvgG::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK5QSvgG4typeEv(const QSvgG *self) {
  return self->type();
}

//  bool QSvgG::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSvgG22requiresGroupRenderingEv(const QSvgG *self) {
  return self->requiresGroupRendering();
}

//  a Python function taken by a CuteQSvgG, for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgG(QSvgG *self, const char *key, void *call) {
  return static_cast<CuteQSvgG *>(self)->take(key, call);
}

//  Type QSvgG::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK5QSvgG4typeEv(const QSvgG *self) {
  return self->QSvgG::type();
}

//  bool QSvgG::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK5QSvgG22requiresGroupRenderingEv(const QSvgG *self) {
  return self->QSvgG::requiresGroupRendering();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgG::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN5QSvgG11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgG *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgG::drawCommand(a0, *a1);
}

//  bool QSvgG::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK5QSvgG14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgG *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->QSvgG::shouldDrawNode(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgG, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgG() {
  return new QMetaType(QMetaType::fromType<QSvgG>());
}
