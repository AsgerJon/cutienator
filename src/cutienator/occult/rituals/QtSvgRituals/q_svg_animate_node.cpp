//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvganimate_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvganimate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgAnimateNode that Python can take functions over in. Every QSvgAnimateNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgAnimateNodeCall0)(const void *, int *);
typedef bool (*CuteQSvgAnimateNodeCall1)(const void *, int *);
typedef void (*CuteQSvgAnimateNodeCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgAnimateNodeCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgAnimateNodeCall4)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef int (*CuteQSvgAnimateNodeCall5)(const void *, int *);
typedef const QRectF * (*CuteQSvgAnimateNodeCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgAnimateNodeCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgAnimateNodeCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgAnimateNodeCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgAnimateNodeCall10)(const void *, int *);
typedef void (*CuteQSvgAnimateNodeCall11)(const void *, QSvgAbstractAnimatedProperty *, int *);
class CuteQSvgAnimateNode : public QSvgAnimateNode {
public:
  using QSvgAnimateNode::QSvgAnimateNode;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QSvgAbstractAnimation13animationTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgAbstractAnimation8isActiveEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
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

  //  AnimationType QSvgAnimateNode::animationType() const
  QSvgAbstractAnimation::AnimationType animationType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgAnimateNodeCall0 call = reinterpret_cast<CuteQSvgAnimateNodeCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgAbstractAnimation::AnimationType>(given);
    }
    return QSvgAnimateNode::animationType();
  }

  //  bool QSvgAnimateNode::isActive() const
  bool isActive() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgAnimateNodeCall1 call = reinterpret_cast<CuteQSvgAnimateNodeCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgAnimateNode::isActive();
  }

  //  void QSvgAnimateNode::drawCommand(QPainter *p, QSvgExtraStates
  //      &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgAnimateNodeCall2 call = reinterpret_cast<CuteQSvgAnimateNodeCall2>(taken[2]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgAnimateNode::drawCommand(p, states);
  }

  //  bool QSvgAnimateNode::shouldDrawNode(QPainter *p, QSvgExtraStates
  //      &states) const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgAnimateNodeCall3 call = reinterpret_cast<CuteQSvgAnimateNodeCall3>(taken[3]);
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
    if (taken[4]) {
      int handled = 0;
      CuteQSvgAnimateNodeCall4 call = reinterpret_cast<CuteQSvgAnimateNodeCall4>(taken[4]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  Type QSvgNode::type() const
  QSvgNode::Type type() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgAnimateNodeCall5 call = reinterpret_cast<CuteQSvgAnimateNodeCall5>(taken[5]);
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
      CuteQSvgAnimateNodeCall6 call = reinterpret_cast<CuteQSvgAnimateNodeCall6>(taken[6]);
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
      CuteQSvgAnimateNodeCall7 call = reinterpret_cast<CuteQSvgAnimateNodeCall7>(taken[7]);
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
      CuteQSvgAnimateNodeCall8 call = reinterpret_cast<CuteQSvgAnimateNodeCall8>(taken[8]);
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
      CuteQSvgAnimateNodeCall9 call = reinterpret_cast<CuteQSvgAnimateNodeCall9>(taken[9]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQSvgAnimateNodeCall10 call = reinterpret_cast<CuteQSvgAnimateNodeCall10>(taken[10]);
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
      CuteQSvgAnimateNodeCall11 call = reinterpret_cast<CuteQSvgAnimateNodeCall11>(taken[11]);
      call(this, property, &handled);
      if (handled) return;
    }
    QSvgAbstractAnimation::appendProperty(property);
  }
};

//  QSvgAnimateNode::QSvgAnimateNode()
extern "C" Q_DECL_EXPORT
QSvgAnimateNode *ritual_ZN15QSvgAnimateNodeC1Ev() {
  return new CuteQSvgAnimateNode();
}

//  QSvgAnimateNode::QSvgAnimateNode(QSvgNode *parent)
extern "C" Q_DECL_EXPORT
QSvgAnimateNode *ritual_ZN15QSvgAnimateNodeC1EP8QSvgNode(QSvgNode *parent) {
  return new CuteQSvgAnimateNode(parent);
}

//  QSvgAnimateNode::~QSvgAnimateNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgAnimateNodeD1Ev(QSvgAnimateNode *self) {
  delete self;
}

//  void QSvgAnimateNode::setLinkId(const QString &link)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgAnimateNode9setLinkIdERK7QString(
    QSvgAnimateNode *self,
    const QString *link) {
  self->setLinkId(*link);
}

//  const QString &QSvgAnimateNode::linkId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSvgAnimateNode6linkIdEv(const QSvgAnimateNode *self) {
  return new QString(self->linkId());
}

//  AnimationType QSvgAnimateNode::animationType() const
extern "C" Q_DECL_EXPORT
QSvgAbstractAnimation::AnimationType ritual_ZNK15QSvgAnimateNode13animationTypeEv(
    const QSvgAnimateNode *self) {
  return self->animationType();
}

//  bool QSvgAnimateNode::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSvgAnimateNode8isActiveEv(const QSvgAnimateNode *self) {
  return self->isActive();
}

//  void QSvgAnimateNode::setRunningTime(int startMs, int durMs, int endMs,
//      int by)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgAnimateNode14setRunningTimeEiiii(
    QSvgAnimateNode *self,
    int startMs,
    int durMs,
    int endMs,
    int by) {
  self->setRunningTime(startMs, durMs, endMs, by);
}

//  void QSvgAnimateNode::setRepeatCount(qreal repeatCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgAnimateNode14setRepeatCountEd(
    QSvgAnimateNode *self,
    qreal repeatCount) {
  self->setRepeatCount(repeatCount);
}

//  void QSvgAnimateNode::setFill(Fill fill)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgAnimateNode7setFillENS_4FillE(
    QSvgAnimateNode *self,
    QSvgAnimateNode::Fill fill) {
  self->setFill(fill);
}

//  Fill QSvgAnimateNode::fill() const
extern "C" Q_DECL_EXPORT
QSvgAnimateNode::Fill ritual_ZNK15QSvgAnimateNode4fillEv(
    const QSvgAnimateNode *self) {
  return self->fill();
}

//  void QSvgAnimateNode::setAdditiveType(Additive additive)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgAnimateNode15setAdditiveTypeENS_8AdditiveE(
    QSvgAnimateNode *self,
    QSvgAnimateNode::Additive additive) {
  self->setAdditiveType(additive);
}

//  Additive QSvgAnimateNode::additiveType() const
extern "C" Q_DECL_EXPORT
QSvgAnimateNode::Additive ritual_ZNK15QSvgAnimateNode12additiveTypeEv(
    const QSvgAnimateNode *self) {
  return self->additiveType();
}

//  void QSvgAnimateNode::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgAnimateNode11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgAnimateNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  bool QSvgAnimateNode::shouldDrawNode(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSvgAnimateNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgAnimateNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->shouldDrawNode(p, *states);
}

//  QSvgAnimateNode as the QSvgAbstractAnimation it is built on
extern "C" Q_DECL_EXPORT
QSvgAbstractAnimation *ritual_cast_QSvgAnimateNode_QSvgAbstractAnimation(
    QSvgAnimateNode *self) {
  return static_cast<QSvgAbstractAnimation *>(self);
}

//  a Python function taken by a CuteQSvgAnimateNode, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgAnimateNode(
    QSvgAnimateNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgAnimateNode *>(self)->take(key, call);
}

//  AnimationType QSvgAnimateNode::animationType() const
extern "C" Q_DECL_EXPORT
QSvgAbstractAnimation::AnimationType ritual_own_ZNK15QSvgAnimateNode13animationTypeEv(
    const QSvgAnimateNode *self) {
  return self->QSvgAnimateNode::animationType();
}

//  bool QSvgAnimateNode::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QSvgAnimateNode8isActiveEv(
    const QSvgAnimateNode *self) {
  return self->QSvgAnimateNode::isActive();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QSvgAnimateNode::m_end
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgAnimateNode5m_end(QSvgAnimateNode *self) {
  return self->m_end;
}

//  writes the data member qreal QSvgAnimateNode::m_end
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgAnimateNode5m_end(QSvgAnimateNode *self, qreal value) {
  self->m_end = value;
}

//  reads the data member Fill QSvgAnimateNode::m_fill
extern "C" Q_DECL_EXPORT
QSvgAnimateNode::Fill ritual_get_15QSvgAnimateNode6m_fill(
    QSvgAnimateNode *self) {
  return self->m_fill;
}

//  writes the data member Fill QSvgAnimateNode::m_fill
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgAnimateNode6m_fill(
    QSvgAnimateNode *self,
    QSvgAnimateNode::Fill value) {
  self->m_fill = value;
}

//  reads the data member Additive QSvgAnimateNode::m_additive
extern "C" Q_DECL_EXPORT
QSvgAnimateNode::Additive ritual_get_15QSvgAnimateNode10m_additive(
    QSvgAnimateNode *self) {
  return self->m_additive;
}

//  writes the data member Additive QSvgAnimateNode::m_additive
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgAnimateNode10m_additive(
    QSvgAnimateNode *self,
    QSvgAnimateNode::Additive value) {
  self->m_additive = value;
}

//  reads the data member QString QSvgAnimateNode::m_linkId
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QSvgAnimateNode8m_linkId(QSvgAnimateNode *self) {
  return new QString(self->m_linkId);
}

//  writes the data member QString QSvgAnimateNode::m_linkId
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgAnimateNode8m_linkId(
    QSvgAnimateNode *self,
    const QString *value) {
  self->m_linkId = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgAnimateNode::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QSvgAnimateNode11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgAnimateNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgAnimateNode::drawCommand(p, *states);
}

//  bool QSvgAnimateNode::shouldDrawNode(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QSvgAnimateNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgAnimateNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->QSvgAnimateNode::shouldDrawNode(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgAnimateNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgAnimateNode() {
  return new QMetaType(QMetaType::fromType<QSvgAnimateNode>());
}
