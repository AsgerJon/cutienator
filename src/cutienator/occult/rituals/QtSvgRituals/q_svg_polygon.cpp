//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvggraphics_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvggraphics_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpolygon.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <cstring>

//  A QSvgPolygon that Python can take functions over in. Every QSvgPolygon
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSvgPolygonCall0)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef void (*CuteQSvgPolygonCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgPolygonCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgPolygonCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPolygonCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPolygonCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPolygonCall6)(const void *, int *);
typedef const QRectF * (*CuteQSvgPolygonCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPolygonCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgPolygon : public QSvgPolygon {
public:
  using QSvgPolygon::QSvgPolygon;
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
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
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

  //  bool QSvgPolygon::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgPolygonCall0 call = reinterpret_cast<CuteQSvgPolygonCall0>(taken[0]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgPolygon::separateFillStroke(a0, a1);
  }

  //  void QSvgPolygon::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgPolygonCall1 call = reinterpret_cast<CuteQSvgPolygonCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgPolygon::drawCommand(p, states);
  }

  //  Type QSvgPolygon::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgPolygonCall2 call = reinterpret_cast<CuteQSvgPolygonCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgPolygon::type();
  }

  //  QRectF QSvgPolygon::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgPolygonCall3 call = reinterpret_cast<CuteQSvgPolygonCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPolygon::internalFastBounds(p, states);
  }

  //  QRectF QSvgPolygon::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgPolygonCall4 call = reinterpret_cast<CuteQSvgPolygonCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPolygon::internalBounds(p, states);
  }

  //  QRectF QSvgPolygon::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgPolygonCall5 call = reinterpret_cast<CuteQSvgPolygonCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPolygon::decoratedInternalBounds(p, states);
  }

  //  bool QSvgPolygon::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgPolygonCall6 call = reinterpret_cast<CuteQSvgPolygonCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgPolygon::requiresGroupRendering();
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgPolygonCall7 call = reinterpret_cast<CuteQSvgPolygonCall7>(taken[7]);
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
      CuteQSvgPolygonCall8 call = reinterpret_cast<CuteQSvgPolygonCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgPolygon::QSvgPolygon(QSvgNode *parent, const QPolygonF &poly)
extern "C" Q_DECL_EXPORT
QSvgPolygon *ritual_ZN11QSvgPolygonC1EP8QSvgNodeRK9QPolygonF(
    QSvgNode *parent,
    const QPolygonF *poly) {
  return new CuteQSvgPolygon(parent, *poly);
}

//  QSvgPolygon::~QSvgPolygon()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgPolygonD1Ev(QSvgPolygon *self) {
  delete self;
}

//  bool QSvgPolygon::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgPolygon18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgPolygon *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->separateFillStroke(a0, *a1);
}

//  void QSvgPolygon::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgPolygon11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgPolygon::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK11QSvgPolygon4typeEv(const QSvgPolygon *self) {
  return self->type();
}

//  QRectF QSvgPolygon::internalFastBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgPolygon18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalFastBounds(p, *states));
}

//  QRectF QSvgPolygon::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgPolygon14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgPolygon::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgPolygon23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  bool QSvgPolygon::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgPolygon22requiresGroupRenderingEv(
    const QSvgPolygon *self) {
  return self->requiresGroupRendering();
}

//  const QPolygonF &QSvgPolygon::polygon() const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK11QSvgPolygon7polygonEv(const QSvgPolygon *self) {
  return new QPolygonF(self->polygon());
}

//  QRectF QSvgPolygon::internalBounds(QPainter *p, QSvgExtraStates &states,
//      BoundsMode mode) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgPolygon14internalBoundsEP8QPainterR15QSvgExtraStatesN8QSvgNode10BoundsModeE(
    const QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states,
    QSvgNode::BoundsMode mode) {
  return new QRectF(self->internalBounds(p, *states, mode));
}

//  a Python function taken by a CuteQSvgPolygon, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgPolygon(
    QSvgPolygon *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgPolygon *>(self)->take(key, call);
}

//  bool QSvgPolygon::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSvgPolygon18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgPolygon *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->QSvgPolygon::separateFillStroke(a0, *a1);
}

//  Type QSvgPolygon::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK11QSvgPolygon4typeEv(const QSvgPolygon *self) {
  return self->QSvgPolygon::type();
}

//  bool QSvgPolygon::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSvgPolygon22requiresGroupRenderingEv(
    const QSvgPolygon *self) {
  return self->QSvgPolygon::requiresGroupRendering();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPolygonF QSvgPolygon::m_poly
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_get_11QSvgPolygon6m_poly(QSvgPolygon *self) {
  return &self->m_poly;
}

//  writes the data member QPolygonF QSvgPolygon::m_poly
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgPolygon6m_poly(
    QSvgPolygon *self,
    const QPolygonF *value) {
  self->m_poly = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgPolygon::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QSvgPolygon11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgPolygon::drawCommand(p, *states);
}

//  QRectF QSvgPolygon::internalFastBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK11QSvgPolygon18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPolygon::internalFastBounds(p, *states));
}

//  QRectF QSvgPolygon::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK11QSvgPolygon14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPolygon::internalBounds(p, *states));
}

//  QRectF QSvgPolygon::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK11QSvgPolygon23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolygon *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPolygon::decoratedInternalBounds(p, *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgPolygon, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgPolygon() {
  return new QMetaType(QMetaType::fromType<QSvgPolygon>());
}
