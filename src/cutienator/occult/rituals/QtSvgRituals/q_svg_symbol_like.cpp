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
#include <QtGui/qtransform.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgSymbolLike that Python can take functions over in. Every QSvgSymbolLike
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgSymbolLikeCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgSymbolLikeCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSymbolLikeCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgSymbolLikeCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSymbolLikeCall4)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef int (*CuteQSvgSymbolLikeCall5)(const void *, int *);
typedef const QRectF * (*CuteQSvgSymbolLikeCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgSymbolLikeCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgSymbolLikeCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgSymbolLike : public QSvgSymbolLike {
public:
  using QSvgSymbolLike::QSvgSymbolLike;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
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

  //  void QSvgSymbolLike::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgSymbolLikeCall0 call = reinterpret_cast<CuteQSvgSymbolLikeCall0>(taken[0]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgSymbolLike::drawCommand(a0, a1);
  }

  //  QRectF QSvgSymbolLike::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgSymbolLikeCall1 call = reinterpret_cast<CuteQSvgSymbolLikeCall1>(taken[1]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgSymbolLike::decoratedInternalBounds(p, states);
  }

  //  bool QSvgSymbolLike::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgSymbolLikeCall2 call = reinterpret_cast<CuteQSvgSymbolLikeCall2>(taken[2]);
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
    if (taken[3]) {
      int handled = 0;
      CuteQSvgSymbolLikeCall3 call = reinterpret_cast<CuteQSvgSymbolLikeCall3>(taken[3]);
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
    if (taken[4]) {
      int handled = 0;
      CuteQSvgSymbolLikeCall4 call = reinterpret_cast<CuteQSvgSymbolLikeCall4>(taken[4]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  Type QSvgNode::type() const
  QSvgNode::Type type() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgSymbolLikeCall5 call = reinterpret_cast<CuteQSvgSymbolLikeCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgNode::Type();
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgSymbolLikeCall6 call = reinterpret_cast<CuteQSvgSymbolLikeCall6>(taken[6]);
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
      CuteQSvgSymbolLikeCall7 call = reinterpret_cast<CuteQSvgSymbolLikeCall7>(taken[7]);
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
      CuteQSvgSymbolLikeCall8 call = reinterpret_cast<CuteQSvgSymbolLikeCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgSymbolLike::QSvgSymbolLike(QSvgNode *parent, QRectF bounds, QRectF
//      viewBox, QPointF refP, QSvgSymbolLike::PreserveAspectRatios
//      pAspectRatios, QSvgSymbolLike::Overflow overflow)
extern "C" Q_DECL_EXPORT
QSvgSymbolLike *ritual_ZN14QSvgSymbolLikeC1EP8QSvgNode6QRectFS2_7QPointF6QFlagsINS_19PreserveAspectRatioEENS_8OverflowE(
    QSvgNode *parent,
    const QRectF *bounds,
    const QRectF *viewBox,
    const QPointF *refP,
    int pAspectRatios,
    QSvgSymbolLike::Overflow overflow) {
  return new CuteQSvgSymbolLike(
      parent,
      *bounds,
      *viewBox,
      *refP,
      QFlags<QSvgSymbolLike::PreserveAspectRatio>::fromInt(pAspectRatios),
      overflow);
}

//  QSvgSymbolLike::~QSvgSymbolLike()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSvgSymbolLikeD1Ev(QSvgSymbolLike *self) {
  delete self;
}

//  void QSvgSymbolLike::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSvgSymbolLike11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgSymbolLike *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  QRectF QSvgSymbolLike::decoratedInternalBounds(QPainter *p,
//      QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK14QSvgSymbolLike23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgSymbolLike *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  bool QSvgSymbolLike::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSvgSymbolLike22requiresGroupRenderingEv(
    const QSvgSymbolLike *self) {
  return self->requiresGroupRendering();
}

//  QRectF QSvgSymbolLike::viewBox() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK14QSvgSymbolLike7viewBoxEv(const QSvgSymbolLike *self) {
  return new QRectF(self->viewBox());
}

//  QRectF QSvgSymbolLike::rect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK14QSvgSymbolLike4rectEv(const QSvgSymbolLike *self) {
  return new QRectF(self->rect());
}

//  QPointF QSvgSymbolLike::refP() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK14QSvgSymbolLike4refPEv(const QSvgSymbolLike *self) {
  return new QPointF(self->refP());
}

//  QTransform QSvgSymbolLike::aspectRatioTransform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK14QSvgSymbolLike20aspectRatioTransformEv(
    const QSvgSymbolLike *self) {
  return new QTransform(self->aspectRatioTransform());
}

//  QRectF QSvgSymbolLike::clipRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK14QSvgSymbolLike8clipRectEv(const QSvgSymbolLike *self) {
  return new QRectF(self->clipRect());
}

//  Overflow QSvgSymbolLike::overflow() const
extern "C" Q_DECL_EXPORT
QSvgSymbolLike::Overflow ritual_ZNK14QSvgSymbolLike8overflowEv(
    const QSvgSymbolLike *self) {
  return self->overflow();
}

//  PreserveAspectRatios QSvgSymbolLike::preserveAspectRatios() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QSvgSymbolLike20preserveAspectRatiosEv(
    const QSvgSymbolLike *self) {
  return static_cast<int>(self->preserveAspectRatios().toInt());
}

//  void QSvgSymbolLike::setPainterToRectAndAdjustment(QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QSvgSymbolLike29setPainterToRectAndAdjustmentEP8QPainter(
    const QSvgSymbolLike *self,
    QPainter *p) {
  self->setPainterToRectAndAdjustment(p);
}

//  a Python function taken by a CuteQSvgSymbolLike, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgSymbolLike(
    QSvgSymbolLike *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgSymbolLike *>(self)->take(key, call);
}

//  bool QSvgSymbolLike::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QSvgSymbolLike22requiresGroupRenderingEv(
    const QSvgSymbolLike *self) {
  return self->QSvgSymbolLike::requiresGroupRendering();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRectF QSvgSymbolLike::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_14QSvgSymbolLike6m_rect(QSvgSymbolLike *self) {
  return &self->m_rect;
}

//  writes the data member QRectF QSvgSymbolLike::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgSymbolLike6m_rect(
    QSvgSymbolLike *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QRectF QSvgSymbolLike::m_viewBox
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_14QSvgSymbolLike9m_viewBox(QSvgSymbolLike *self) {
  return &self->m_viewBox;
}

//  writes the data member QRectF QSvgSymbolLike::m_viewBox
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgSymbolLike9m_viewBox(
    QSvgSymbolLike *self,
    const QRectF *value) {
  self->m_viewBox = *value;
}

//  reads the data member QPointF QSvgSymbolLike::m_refP
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_14QSvgSymbolLike6m_refP(QSvgSymbolLike *self) {
  return &self->m_refP;
}

//  writes the data member QPointF QSvgSymbolLike::m_refP
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgSymbolLike6m_refP(
    QSvgSymbolLike *self,
    const QPointF *value) {
  self->m_refP = *value;
}

//  reads the data member PreserveAspectRatios
//      QSvgSymbolLike::m_pAspectRatios
extern "C" Q_DECL_EXPORT
int ritual_get_14QSvgSymbolLike15m_pAspectRatios(QSvgSymbolLike *self) {
  return static_cast<int>(self->m_pAspectRatios.toInt());
}

//  writes the data member PreserveAspectRatios
//      QSvgSymbolLike::m_pAspectRatios
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgSymbolLike15m_pAspectRatios(
    QSvgSymbolLike *self,
    int value) {
  self->m_pAspectRatios = QFlags<QSvgSymbolLike::PreserveAspectRatio>::fromInt(value);
}

//  reads the data member Overflow QSvgSymbolLike::m_overflow
extern "C" Q_DECL_EXPORT
QSvgSymbolLike::Overflow ritual_get_14QSvgSymbolLike10m_overflow(
    QSvgSymbolLike *self) {
  return self->m_overflow;
}

//  writes the data member Overflow QSvgSymbolLike::m_overflow
extern "C" Q_DECL_EXPORT
void ritual_set_14QSvgSymbolLike10m_overflow(
    QSvgSymbolLike *self,
    QSvgSymbolLike::Overflow value) {
  self->m_overflow = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgSymbolLike::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QSvgSymbolLike11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgSymbolLike *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgSymbolLike::drawCommand(a0, *a1);
}

//  QRectF QSvgSymbolLike::decoratedInternalBounds(QPainter *p,
//      QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK14QSvgSymbolLike23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgSymbolLike *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(
      self->QSvgSymbolLike::decoratedInternalBounds(
          p,
          *states));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgSymbolLike, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgSymbolLike() {
  return new QMetaType(QMetaType::fromType<QSvgSymbolLike>());
}
