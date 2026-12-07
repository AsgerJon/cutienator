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

//  A QSvgPolyline that Python can take functions over in. Every QSvgPolyline
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSvgPolylineCall0)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef void (*CuteQSvgPolylineCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgPolylineCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgPolylineCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPolylineCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPolylineCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPolylineCall6)(const void *, int *);
typedef const QRectF * (*CuteQSvgPolylineCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPolylineCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgPolyline : public QSvgPolyline {
public:
  using QSvgPolyline::QSvgPolyline;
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

  //  bool QSvgPolyline::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgPolylineCall0 call = reinterpret_cast<CuteQSvgPolylineCall0>(taken[0]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgPolyline::separateFillStroke(a0, a1);
  }

  //  void QSvgPolyline::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgPolylineCall1 call = reinterpret_cast<CuteQSvgPolylineCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgPolyline::drawCommand(p, states);
  }

  //  Type QSvgPolyline::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgPolylineCall2 call = reinterpret_cast<CuteQSvgPolylineCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgPolyline::type();
  }

  //  QRectF QSvgPolyline::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgPolylineCall3 call = reinterpret_cast<CuteQSvgPolylineCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPolyline::internalFastBounds(p, states);
  }

  //  QRectF QSvgPolyline::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgPolylineCall4 call = reinterpret_cast<CuteQSvgPolylineCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPolyline::internalBounds(p, states);
  }

  //  QRectF QSvgPolyline::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgPolylineCall5 call = reinterpret_cast<CuteQSvgPolylineCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgPolyline::decoratedInternalBounds(p, states);
  }

  //  bool QSvgPolyline::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgPolylineCall6 call = reinterpret_cast<CuteQSvgPolylineCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgPolyline::requiresGroupRendering();
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgPolylineCall7 call = reinterpret_cast<CuteQSvgPolylineCall7>(taken[7]);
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
      CuteQSvgPolylineCall8 call = reinterpret_cast<CuteQSvgPolylineCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgPolyline::QSvgPolyline(QSvgNode *parent, const QPolygonF &poly)
extern "C" Q_DECL_EXPORT
QSvgPolyline *ritual_ZN12QSvgPolylineC1EP8QSvgNodeRK9QPolygonF(
    QSvgNode *parent,
    const QPolygonF *poly) {
  return new CuteQSvgPolyline(parent, *poly);
}

//  QSvgPolyline::~QSvgPolyline()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgPolylineD1Ev(QSvgPolyline *self) {
  delete self;
}

//  bool QSvgPolyline::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSvgPolyline18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgPolyline *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->separateFillStroke(a0, *a1);
}

//  void QSvgPolyline::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSvgPolyline11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  Type QSvgPolyline::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK12QSvgPolyline4typeEv(const QSvgPolyline *self) {
  return self->type();
}

//  QRectF QSvgPolyline::internalFastBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK12QSvgPolyline18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalFastBounds(p, *states));
}

//  QRectF QSvgPolyline::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK12QSvgPolyline14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgPolyline::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK12QSvgPolyline23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  bool QSvgPolyline::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QSvgPolyline22requiresGroupRenderingEv(
    const QSvgPolyline *self) {
  return self->requiresGroupRendering();
}

//  const QPolygonF &QSvgPolyline::polygon() const
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_ZNK12QSvgPolyline7polygonEv(const QSvgPolyline *self) {
  return new QPolygonF(self->polygon());
}

//  QRectF QSvgPolyline::internalBounds(QPainter *p, QSvgExtraStates &states,
//      BoundsMode mode) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK12QSvgPolyline14internalBoundsEP8QPainterR15QSvgExtraStatesN8QSvgNode10BoundsModeE(
    const QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states,
    QSvgNode::BoundsMode mode) {
  return new QRectF(self->internalBounds(p, *states, mode));
}

//  a Python function taken by a CuteQSvgPolyline, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgPolyline(
    QSvgPolyline *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgPolyline *>(self)->take(key, call);
}

//  bool QSvgPolyline::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QSvgPolyline18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgPolyline *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->QSvgPolyline::separateFillStroke(a0, *a1);
}

//  Type QSvgPolyline::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK12QSvgPolyline4typeEv(
    const QSvgPolyline *self) {
  return self->QSvgPolyline::type();
}

//  bool QSvgPolyline::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QSvgPolyline22requiresGroupRenderingEv(
    const QSvgPolyline *self) {
  return self->QSvgPolyline::requiresGroupRendering();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPolygonF QSvgPolyline::m_poly
extern "C" Q_DECL_EXPORT
QPolygonF *ritual_get_12QSvgPolyline6m_poly(QSvgPolyline *self) {
  return &self->m_poly;
}

//  writes the data member QPolygonF QSvgPolyline::m_poly
extern "C" Q_DECL_EXPORT
void ritual_set_12QSvgPolyline6m_poly(
    QSvgPolyline *self,
    const QPolygonF *value) {
  self->m_poly = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgPolyline::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QSvgPolyline11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgPolyline::drawCommand(p, *states);
}

//  QRectF QSvgPolyline::internalFastBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK12QSvgPolyline18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPolyline::internalFastBounds(p, *states));
}

//  QRectF QSvgPolyline::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK12QSvgPolyline14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPolyline::internalBounds(p, *states));
}

//  QRectF QSvgPolyline::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK12QSvgPolyline23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgPolyline *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgPolyline::decoratedInternalBounds(p, *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgPolyline, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgPolyline() {
  return new QMetaType(QMetaType::fromType<QSvgPolyline>());
}
