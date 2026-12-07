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

//  A QSvgMarker that Python can take functions over in. Every QSvgMarker
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgMarkerCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgMarkerCall1)(const void *, int *);
typedef const QRectF * (*CuteQSvgMarkerCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgMarkerCall3)(const void *, int *);
typedef const QRectF * (*CuteQSvgMarkerCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgMarkerCall5)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgMarkerCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgMarkerCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgMarkerCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgMarker : public QSvgMarker {
public:
  using QSvgMarker::QSvgMarker;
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

  //  void QSvgMarker::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgMarkerCall0 call = reinterpret_cast<CuteQSvgMarkerCall0>(taken[0]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgMarker::drawCommand(p, states);
  }

  //  Type QSvgMarker::type() const
  QSvgNode::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgMarkerCall1 call = reinterpret_cast<CuteQSvgMarkerCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgMarker::type();
  }

  //  QRectF QSvgSymbolLike::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgMarkerCall2 call = reinterpret_cast<CuteQSvgMarkerCall2>(taken[2]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgSymbolLike::decoratedInternalBounds(p, states);
  }

  //  bool QSvgSymbolLike::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgMarkerCall3 call = reinterpret_cast<CuteQSvgMarkerCall3>(taken[3]);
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
      CuteQSvgMarkerCall4 call = reinterpret_cast<CuteQSvgMarkerCall4>(taken[4]);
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
      CuteQSvgMarkerCall5 call = reinterpret_cast<CuteQSvgMarkerCall5>(taken[5]);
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
      CuteQSvgMarkerCall6 call = reinterpret_cast<CuteQSvgMarkerCall6>(taken[6]);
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
      CuteQSvgMarkerCall7 call = reinterpret_cast<CuteQSvgMarkerCall7>(taken[7]);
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
      CuteQSvgMarkerCall8 call = reinterpret_cast<CuteQSvgMarkerCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgMarker::QSvgMarker(QSvgNode *parent, QRectF bounds, QRectF viewBox,
//      QPointF refP, QSvgSymbolLike::PreserveAspectRatios pAspectRatios,
//      QSvgSymbolLike::Overflow overflow, Orientation orientation, qreal
//      orientationAngle, MarkerUnits markerUnits)
extern "C" Q_DECL_EXPORT
QSvgMarker *ritual_ZN10QSvgMarkerC1EP8QSvgNode6QRectFS2_7QPointF6QFlagsIN14QSvgSymbolLike19PreserveAspectRatioEENS5_8OverflowENS_11OrientationEdNS_11MarkerUnitsE(
    QSvgNode *parent,
    const QRectF *bounds,
    const QRectF *viewBox,
    const QPointF *refP,
    int pAspectRatios,
    QSvgSymbolLike::Overflow overflow,
    QSvgMarker::Orientation orientation,
    qreal orientationAngle,
    QSvgMarker::MarkerUnits markerUnits) {
  return new CuteQSvgMarker(
      parent,
      *bounds,
      *viewBox,
      *refP,
      QFlags<QSvgSymbolLike::PreserveAspectRatio>::fromInt(pAspectRatios),
      overflow,
      orientation,
      orientationAngle,
      markerUnits);
}

//  QSvgMarker::~QSvgMarker()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgMarkerD1Ev(QSvgMarker *self) {
  delete self;
}

//  void QSvgMarker::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgMarker11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgMarker *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  void QSvgMarker::drawMarkersForNode(QSvgNode *node, QPainter *p,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgMarker18drawMarkersForNodeEP8QSvgNodeP8QPainterR15QSvgExtraStates(
    QSvgNode *node,
    QPainter *p,
    QSvgExtraStates *states) {
  QSvgMarker::drawMarkersForNode(node, p, *states);
}

//  QRectF QSvgMarker::markersBoundsForNode(const QSvgNode *node, QPainter
//      *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZN10QSvgMarker20markersBoundsForNodeEPK8QSvgNodeP8QPainterR15QSvgExtraStates(
    const QSvgNode *node,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(QSvgMarker::markersBoundsForNode(node, p, *states));
}

//  Orientation QSvgMarker::orientation() const
extern "C" Q_DECL_EXPORT
QSvgMarker::Orientation ritual_ZNK10QSvgMarker11orientationEv(
    const QSvgMarker *self) {
  return self->orientation();
}

//  qreal QSvgMarker::orientationAngle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QSvgMarker16orientationAngleEv(const QSvgMarker *self) {
  return self->orientationAngle();
}

//  MarkerUnits QSvgMarker::markerUnits() const
extern "C" Q_DECL_EXPORT
QSvgMarker::MarkerUnits ritual_ZNK10QSvgMarker11markerUnitsEv(
    const QSvgMarker *self) {
  return self->markerUnits();
}

//  Type QSvgMarker::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK10QSvgMarker4typeEv(const QSvgMarker *self) {
  return self->type();
}

//  void QSvgMarker::drawHelper(const QSvgNode *node, QPainter *p,
//      QSvgExtraStates &states, QRectF *boundingRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSvgMarker10drawHelperEPK8QSvgNodeP8QPainterR15QSvgExtraStatesP6QRectF(
    const QSvgNode *node,
    QPainter *p,
    QSvgExtraStates *states,
    QRectF *boundingRect) {
  QSvgMarker::drawHelper(node, p, *states, boundingRect);
}

//  a Python function taken by a CuteQSvgMarker, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgMarker(QSvgMarker *self, const char *key, void *call) {
  return static_cast<CuteQSvgMarker *>(self)->take(key, call);
}

//  Type QSvgMarker::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK10QSvgMarker4typeEv(const QSvgMarker *self) {
  return self->QSvgMarker::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Orientation QSvgMarker::m_orientation
extern "C" Q_DECL_EXPORT
QSvgMarker::Orientation ritual_get_10QSvgMarker13m_orientation(
    QSvgMarker *self) {
  return self->m_orientation;
}

//  writes the data member Orientation QSvgMarker::m_orientation
extern "C" Q_DECL_EXPORT
void ritual_set_10QSvgMarker13m_orientation(
    QSvgMarker *self,
    QSvgMarker::Orientation value) {
  self->m_orientation = value;
}

//  reads the data member qreal QSvgMarker::m_orientationAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QSvgMarker18m_orientationAngle(QSvgMarker *self) {
  return self->m_orientationAngle;
}

//  writes the data member qreal QSvgMarker::m_orientationAngle
extern "C" Q_DECL_EXPORT
void ritual_set_10QSvgMarker18m_orientationAngle(
    QSvgMarker *self,
    qreal value) {
  self->m_orientationAngle = value;
}

//  reads the data member MarkerUnits QSvgMarker::m_markerUnits
extern "C" Q_DECL_EXPORT
QSvgMarker::MarkerUnits ritual_get_10QSvgMarker13m_markerUnits(
    QSvgMarker *self) {
  return self->m_markerUnits;
}

//  writes the data member MarkerUnits QSvgMarker::m_markerUnits
extern "C" Q_DECL_EXPORT
void ritual_set_10QSvgMarker13m_markerUnits(
    QSvgMarker *self,
    QSvgMarker::MarkerUnits value) {
  self->m_markerUnits = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgMarker::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSvgMarker11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgMarker *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgMarker::drawCommand(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgMarker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgMarker() {
  return new QMetaType(QMetaType::fromType<QSvgMarker>());
}
