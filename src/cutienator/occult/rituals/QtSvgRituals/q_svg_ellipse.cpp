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

//  A QSvgEllipse that Python can take functions over in. Every QSvgEllipse
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSvgEllipseCall0)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef void (*CuteQSvgEllipseCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgEllipseCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgEllipseCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgEllipseCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgEllipseCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgEllipseCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgEllipseCall7)(const void *, int *);
typedef bool (*CuteQSvgEllipseCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgEllipse : public QSvgEllipse {
public:
  using QSvgEllipse::QSvgEllipse;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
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

  //  bool QSvgEllipse::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgEllipseCall0 call = reinterpret_cast<CuteQSvgEllipseCall0>(taken[0]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgEllipse::separateFillStroke(a0, a1);
  }

  //  void QSvgEllipse::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgEllipseCall1 call = reinterpret_cast<CuteQSvgEllipseCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgEllipse::drawCommand(p, states);
  }

  //  Type QSvgEllipse::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgEllipseCall2 call = reinterpret_cast<CuteQSvgEllipseCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgEllipse::type();
  }

  //  QRectF QSvgEllipse::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgEllipseCall3 call = reinterpret_cast<CuteQSvgEllipseCall3>(taken[3]);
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
      CuteQSvgEllipseCall4 call = reinterpret_cast<CuteQSvgEllipseCall4>(taken[4]);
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
      CuteQSvgEllipseCall5 call = reinterpret_cast<CuteQSvgEllipseCall5>(taken[5]);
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
      CuteQSvgEllipseCall6 call = reinterpret_cast<CuteQSvgEllipseCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgEllipseCall7 call = reinterpret_cast<CuteQSvgEllipseCall7>(taken[7]);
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
      CuteQSvgEllipseCall8 call = reinterpret_cast<CuteQSvgEllipseCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgEllipse::QSvgEllipse(QSvgNode *parent, const QRectF &rect)
extern "C" Q_DECL_EXPORT
QSvgEllipse *ritual_ZN11QSvgEllipseC1EP8QSvgNodeRK6QRectF(
    QSvgNode *parent,
    const QRectF *rect) {
  return new CuteQSvgEllipse(parent, *rect);
}

//  QSvgEllipse::~QSvgEllipse()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgEllipseD1Ev(QSvgEllipse *self) {
  delete self;
}

//  bool QSvgEllipse::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgEllipse18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgEllipse *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->separateFillStroke(a0, *a1);
}

//  void QSvgEllipse::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgEllipse11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgEllipse::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK11QSvgEllipse4typeEv(const QSvgEllipse *self) {
  return self->type();
}

//  QRectF QSvgEllipse::internalFastBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgEllipse18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalFastBounds(p, *states));
}

//  QRectF QSvgEllipse::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgEllipse14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgEllipse::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgEllipse23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  QRectF QSvgEllipse::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgEllipse4rectEv(const QSvgEllipse *self) {
  return new QRectF(self->rect());
}

//  a Python function taken by a CuteQSvgEllipse, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgEllipse(
    QSvgEllipse *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgEllipse *>(self)->take(key, call);
}

//  bool QSvgEllipse::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSvgEllipse18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgEllipse *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->QSvgEllipse::separateFillStroke(a0, *a1);
}

//  Type QSvgEllipse::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK11QSvgEllipse4typeEv(const QSvgEllipse *self) {
  return self->QSvgEllipse::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRectF QSvgEllipse::m_bounds
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_11QSvgEllipse8m_bounds(QSvgEllipse *self) {
  return &self->m_bounds;
}

//  writes the data member QRectF QSvgEllipse::m_bounds
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgEllipse8m_bounds(
    QSvgEllipse *self,
    const QRectF *value) {
  self->m_bounds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgEllipse::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QSvgEllipse11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgEllipse::drawCommand(p, *states);
}

//  QRectF QSvgEllipse::internalFastBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK11QSvgEllipse18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgEllipse::internalFastBounds(p, *states));
}

//  QRectF QSvgEllipse::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK11QSvgEllipse14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgEllipse::internalBounds(p, *states));
}

//  QRectF QSvgEllipse::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK11QSvgEllipse23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgEllipse *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgEllipse::decoratedInternalBounds(p, *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgEllipse, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgEllipse() {
  return new QMetaType(QMetaType::fromType<QSvgEllipse>());
}
