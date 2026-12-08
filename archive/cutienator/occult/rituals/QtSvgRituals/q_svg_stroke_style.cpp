//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <QtCore/qstring.h>
#include <QtGui/qpen.h>
#include <cstring>

//  A QSvgStrokeStyle that Python can take functions over in. Every QSvgStrokeStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgStrokeStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgStrokeStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgStrokeStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgStrokeStyleCall3)(const void *, int *);
class CuteQSvgStrokeStyle : public QSvgStrokeStyle {
public:
  using QSvgStrokeStyle::QSvgStrokeStyle;
  CuteQSvgStrokeStyle(const QSvgStrokeStyle & other) : QSvgStrokeStyle(other) {}
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty6revertEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty9isDefaultEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QSvgStrokeStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgStrokeStyleCall0 call = reinterpret_cast<CuteQSvgStrokeStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgStrokeStyle::apply(p, node, states);
  }

  //  void QSvgStrokeStyle::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgStrokeStyleCall1 call = reinterpret_cast<CuteQSvgStrokeStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgStrokeStyle::revert(p, states);
  }

  //  Type QSvgStrokeStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgStrokeStyleCall2 call = reinterpret_cast<CuteQSvgStrokeStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgStrokeStyle::type();
  }

  //  bool QSvgStyleProperty::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgStrokeStyleCall3 call = reinterpret_cast<CuteQSvgStrokeStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgStyleProperty::isDefault();
  }
};

//  QSvgStrokeStyle::QSvgStrokeStyle()
extern "C" Q_DECL_EXPORT
QSvgStrokeStyle *ritual_ZN15QSvgStrokeStyleC1Ev() {
  return new CuteQSvgStrokeStyle();
}

//  QSvgStrokeStyle::~QSvgStrokeStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyleD1Ev(QSvgStrokeStyle *self) {
  delete self;
}

//  void QSvgStrokeStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgStrokeStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgStrokeStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgStrokeStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgStrokeStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK15QSvgStrokeStyle4typeEv(
    const QSvgStrokeStyle *self) {
  return self->type();
}

//  void QSvgStrokeStyle::setStroke(QBrush brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle9setStrokeE6QBrush(
    QSvgStrokeStyle *self,
    const QBrush *brush) {
  self->setStroke(*brush);
}

//  void QSvgStrokeStyle::setPaintServer(QSvgPaintServerSharedPtr
//      paintServer)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle14setPaintServerESt10shared_ptrI15QSvgPaintServerE(
    QSvgStrokeStyle *self,
    const QSvgPaintServerSharedPtr *paintServer) {
  self->setPaintServer(*paintServer);
}

//  void QSvgStrokeStyle::setDashArray(const QList<qreal> &dashes)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle12setDashArrayERK5QListIdE(
    QSvgStrokeStyle *self,
    const QList<qreal> *dashes) {
  self->setDashArray(*dashes);
}

//  void QSvgStrokeStyle::setDashArrayNone()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle16setDashArrayNoneEv(QSvgStrokeStyle *self) {
  self->setDashArrayNone();
}

//  void QSvgStrokeStyle::setDashOffset(qreal offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle13setDashOffsetEd(
    QSvgStrokeStyle *self,
    qreal offset) {
  self->setDashOffset(offset);
}

//  void QSvgStrokeStyle::setLineCap(Qt::PenCapStyle cap)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle10setLineCapEN2Qt11PenCapStyleE(
    QSvgStrokeStyle *self,
    Qt::PenCapStyle cap) {
  self->setLineCap(cap);
}

//  void QSvgStrokeStyle::setLineJoin(Qt::PenJoinStyle join)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle11setLineJoinEN2Qt12PenJoinStyleE(
    QSvgStrokeStyle *self,
    Qt::PenJoinStyle join) {
  self->setLineJoin(join);
}

//  void QSvgStrokeStyle::setMiterLimit(qreal limit)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle13setMiterLimitEd(
    QSvgStrokeStyle *self,
    qreal limit) {
  self->setMiterLimit(limit);
}

//  void QSvgStrokeStyle::setOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle10setOpacityEd(
    QSvgStrokeStyle *self,
    qreal opacity) {
  self->setOpacity(opacity);
}

//  void QSvgStrokeStyle::setWidth(qreal width)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle8setWidthEd(
    QSvgStrokeStyle *self,
    qreal width) {
  self->setWidth(width);
}

//  qreal QSvgStrokeStyle::width()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN15QSvgStrokeStyle5widthEv(QSvgStrokeStyle *self) {
  return self->width();
}

//  void QSvgStrokeStyle::setVectorEffect(bool nonScalingStroke)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle15setVectorEffectEb(
    QSvgStrokeStyle *self,
    bool nonScalingStroke) {
  self->setVectorEffect(nonScalingStroke);
}

//  QSvgPaintServer *QSvgStrokeStyle::paintServer() const
extern "C" Q_DECL_EXPORT
QSvgPaintServer *ritual_ZNK15QSvgStrokeStyle11paintServerEv(
    const QSvgStrokeStyle *self) {
  return self->paintServer();
}

//  void QSvgStrokeStyle::setPaintStyleId(const QString &Id)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStrokeStyle15setPaintStyleIdERK7QString(
    QSvgStrokeStyle *self,
    const QString *Id) {
  self->setPaintStyleId(*Id);
}

//  QString QSvgStrokeStyle::paintStyleId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSvgStrokeStyle12paintStyleIdEv(
    const QSvgStrokeStyle *self) {
  return new QString(self->paintStyleId());
}

//  QPen QSvgStrokeStyle::stroke() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK15QSvgStrokeStyle6strokeEv(const QSvgStrokeStyle *self) {
  return new QPen(self->stroke());
}

//  a Python function taken by a CuteQSvgStrokeStyle, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgStrokeStyle(
    QSvgStrokeStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgStrokeStyle *>(self)->take(key, call);
}

//  Type QSvgStrokeStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK15QSvgStrokeStyle4typeEv(
    const QSvgStrokeStyle *self) {
  return self->QSvgStrokeStyle::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgStrokeStyle::QSvgStrokeStyle(const QSvgStrokeStyle &other)
extern "C" Q_DECL_EXPORT
QSvgStrokeStyle *ritual_ZN15QSvgStrokeStyleC1ERKS_(
    const QSvgStrokeStyle *other) {
  return new CuteQSvgStrokeStyle(*other);
}

//  reads the data member QPen QSvgStrokeStyle::m_stroke
extern "C" Q_DECL_EXPORT
QPen *ritual_get_15QSvgStrokeStyle8m_stroke(QSvgStrokeStyle *self) {
  return &self->m_stroke;
}

//  writes the data member QPen QSvgStrokeStyle::m_stroke
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle8m_stroke(
    QSvgStrokeStyle *self,
    const QPen *value) {
  self->m_stroke = *value;
}

//  reads the data member QPen QSvgStrokeStyle::m_oldStroke
extern "C" Q_DECL_EXPORT
QPen *ritual_get_15QSvgStrokeStyle11m_oldStroke(QSvgStrokeStyle *self) {
  return &self->m_oldStroke;
}

//  writes the data member QPen QSvgStrokeStyle::m_oldStroke
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle11m_oldStroke(
    QSvgStrokeStyle *self,
    const QPen *value) {
  self->m_oldStroke = *value;
}

//  reads the data member qreal QSvgStrokeStyle::m_strokeOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgStrokeStyle15m_strokeOpacity(QSvgStrokeStyle *self) {
  return self->m_strokeOpacity;
}

//  writes the data member qreal QSvgStrokeStyle::m_strokeOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle15m_strokeOpacity(
    QSvgStrokeStyle *self,
    qreal value) {
  self->m_strokeOpacity = value;
}

//  reads the data member qreal QSvgStrokeStyle::m_oldStrokeOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgStrokeStyle18m_oldStrokeOpacity(
    QSvgStrokeStyle *self) {
  return self->m_oldStrokeOpacity;
}

//  writes the data member qreal QSvgStrokeStyle::m_oldStrokeOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle18m_oldStrokeOpacity(
    QSvgStrokeStyle *self,
    qreal value) {
  self->m_oldStrokeOpacity = value;
}

//  reads the data member qreal QSvgStrokeStyle::m_strokeDashOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgStrokeStyle18m_strokeDashOffset(
    QSvgStrokeStyle *self) {
  return self->m_strokeDashOffset;
}

//  writes the data member qreal QSvgStrokeStyle::m_strokeDashOffset
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle18m_strokeDashOffset(
    QSvgStrokeStyle *self,
    qreal value) {
  self->m_strokeDashOffset = value;
}

//  reads the data member qreal QSvgStrokeStyle::m_oldStrokeDashOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QSvgStrokeStyle21m_oldStrokeDashOffset(
    QSvgStrokeStyle *self) {
  return self->m_oldStrokeDashOffset;
}

//  writes the data member qreal QSvgStrokeStyle::m_oldStrokeDashOffset
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle21m_oldStrokeDashOffset(
    QSvgStrokeStyle *self,
    qreal value) {
  self->m_oldStrokeDashOffset = value;
}

//  reads the data member QString QSvgStrokeStyle::m_paintStyleId
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QSvgStrokeStyle14m_paintStyleId(
    QSvgStrokeStyle *self) {
  return new QString(self->m_paintStyleId);
}

//  writes the data member QString QSvgStrokeStyle::m_paintStyleId
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle14m_paintStyleId(
    QSvgStrokeStyle *self,
    const QString *value) {
  self->m_paintStyleId = *value;
}

//  reads the data member uint QSvgStrokeStyle::m_vectorEffect
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle14m_vectorEffect(QSvgStrokeStyle *self) {
  return self->m_vectorEffect;
}

//  writes the data member uint QSvgStrokeStyle::m_vectorEffect
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle14m_vectorEffect(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_vectorEffect = value;
}

//  reads the data member uint QSvgStrokeStyle::m_oldVectorEffect
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle17m_oldVectorEffect(QSvgStrokeStyle *self) {
  return self->m_oldVectorEffect;
}

//  writes the data member uint QSvgStrokeStyle::m_oldVectorEffect
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle17m_oldVectorEffect(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_oldVectorEffect = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle11m_strokeSet(QSvgStrokeStyle *self) {
  return self->m_strokeSet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle11m_strokeSet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeSet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeDashArraySet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle20m_strokeDashArraySet(
    QSvgStrokeStyle *self) {
  return self->m_strokeDashArraySet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeDashArraySet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle20m_strokeDashArraySet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeDashArraySet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeDashOffsetSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle21m_strokeDashOffsetSet(
    QSvgStrokeStyle *self) {
  return self->m_strokeDashOffsetSet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeDashOffsetSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle21m_strokeDashOffsetSet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeDashOffsetSet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeLineCapSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle18m_strokeLineCapSet(
    QSvgStrokeStyle *self) {
  return self->m_strokeLineCapSet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeLineCapSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle18m_strokeLineCapSet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeLineCapSet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeLineJoinSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle19m_strokeLineJoinSet(
    QSvgStrokeStyle *self) {
  return self->m_strokeLineJoinSet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeLineJoinSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle19m_strokeLineJoinSet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeLineJoinSet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeMiterLimitSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle21m_strokeMiterLimitSet(
    QSvgStrokeStyle *self) {
  return self->m_strokeMiterLimitSet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeMiterLimitSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle21m_strokeMiterLimitSet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeMiterLimitSet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeOpacitySet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle18m_strokeOpacitySet(
    QSvgStrokeStyle *self) {
  return self->m_strokeOpacitySet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeOpacitySet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle18m_strokeOpacitySet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeOpacitySet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_strokeWidthSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle16m_strokeWidthSet(QSvgStrokeStyle *self) {
  return self->m_strokeWidthSet;
}

//  writes the data member uint QSvgStrokeStyle::m_strokeWidthSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle16m_strokeWidthSet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_strokeWidthSet = value;
}

//  reads the data member uint QSvgStrokeStyle::m_vectorEffectSet
extern "C" Q_DECL_EXPORT
uint ritual_get_15QSvgStrokeStyle17m_vectorEffectSet(QSvgStrokeStyle *self) {
  return self->m_vectorEffectSet;
}

//  writes the data member uint QSvgStrokeStyle::m_vectorEffectSet
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle17m_vectorEffectSet(
    QSvgStrokeStyle *self,
    uint value) {
  self->m_vectorEffectSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgStrokeStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QSvgStrokeStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgStrokeStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgStrokeStyle::apply(p, node, *states);
}

//  void QSvgStrokeStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QSvgStrokeStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgStrokeStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgStrokeStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtSvg/private/qsvgpaintserver_p.h>

//  reads the data member QSvgPaintServerSharedPtr
//      QSvgStrokeStyle::m_paintServer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSvgPaintServer> *ritual_get_15QSvgStrokeStyle13m_paintServer(
    QSvgStrokeStyle *self) {
  return new std::shared_ptr<QSvgPaintServer>(self->m_paintServer);
}

//  writes the data member QSvgPaintServerSharedPtr
//      QSvgStrokeStyle::m_paintServer
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgStrokeStyle13m_paintServer(
    QSvgStrokeStyle *self,
    const std::shared_ptr<QSvgPaintServer> *value) {
  self->m_paintServer = value ? *value : std::shared_ptr<QSvgPaintServer>();
}

//  a std::shared_ptr<QSvgPaintServer> Python holds (get)
extern "C" Q_DECL_EXPORT
QSvgPaintServer *ritual_get_QSvgStrokeStyle__ssp_QSvgPaintServer(
    std::shared_ptr<QSvgPaintServer> *self) {
  return self->get();
}

//  a std::shared_ptr<QSvgPaintServer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSvgPaintServer> *ritual_share_QSvgStrokeStyle__ssp_QSvgPaintServer(
    QSvgPaintServer *self) {
  return new std::shared_ptr<QSvgPaintServer>(self);
}

//  a std::shared_ptr<QSvgPaintServer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSvgStrokeStyle__ssp_QSvgPaintServer(
    std::shared_ptr<QSvgPaintServer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgStrokeStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgStrokeStyle() {
  return new QMetaType(QMetaType::fromType<QSvgStrokeStyle>());
}
