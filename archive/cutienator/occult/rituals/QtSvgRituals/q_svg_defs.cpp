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

//  A QSvgDefs that Python can take functions over in. Every QSvgDefs
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgDefsCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgDefsCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgDefsCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgDefsCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgDefsCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgDefsCall5)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgDefsCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgDefsCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgDefsCall8)(const void *, int *);
class CuteQSvgDefs : public QSvgDefs {
public:
  using QSvgDefs::QSvgDefs;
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
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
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
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void QSvgDefs::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgDefsCall0 call = reinterpret_cast<CuteQSvgDefsCall0>(taken[0]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgDefs::drawCommand(a0, a1);
  }

  //  bool QSvgDefs::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgDefsCall1 call = reinterpret_cast<CuteQSvgDefsCall1>(taken[1]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgDefs::shouldDrawNode(p, states);
  }

  //  Type QSvgDefs::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgDefsCall2 call = reinterpret_cast<CuteQSvgDefsCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgDefs::type();
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgDefsCall3 call = reinterpret_cast<CuteQSvgDefsCall3>(taken[3]);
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
    if (taken[4]) {
      int handled = 0;
      CuteQSvgDefsCall4 call = reinterpret_cast<CuteQSvgDefsCall4>(taken[4]);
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
    if (taken[5]) {
      int handled = 0;
      CuteQSvgDefsCall5 call = reinterpret_cast<CuteQSvgDefsCall5>(taken[5]);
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
      CuteQSvgDefsCall6 call = reinterpret_cast<CuteQSvgDefsCall6>(taken[6]);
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
      CuteQSvgDefsCall7 call = reinterpret_cast<CuteQSvgDefsCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgDefsCall8 call = reinterpret_cast<CuteQSvgDefsCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgDefs::QSvgDefs(QSvgNode *parent)
extern "C" Q_DECL_EXPORT
QSvgDefs *ritual_ZN8QSvgDefsC1EP8QSvgNode(QSvgNode *parent) {
  return new CuteQSvgDefs(parent);
}

//  QSvgDefs::~QSvgDefs()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgDefsD1Ev(QSvgDefs *self) {
  delete self;
}

//  void QSvgDefs::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgDefs11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgDefs *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  bool QSvgDefs::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgDefs14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgDefs *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->shouldDrawNode(p, *states);
}

//  Type QSvgDefs::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK8QSvgDefs4typeEv(const QSvgDefs *self) {
  return self->type();
}

//  a Python function taken by a CuteQSvgDefs, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgDefs(QSvgDefs *self, const char *key, void *call) {
  return static_cast<CuteQSvgDefs *>(self)->take(key, call);
}

//  Type QSvgDefs::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK8QSvgDefs4typeEv(const QSvgDefs *self) {
  return self->QSvgDefs::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgDefs::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QSvgDefs11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgDefs *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgDefs::drawCommand(a0, *a1);
}

//  bool QSvgDefs::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgDefs14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgDefs *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->QSvgDefs::shouldDrawNode(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgDefs, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgDefs() {
  return new QMetaType(QMetaType::fromType<QSvgDefs>());
}
