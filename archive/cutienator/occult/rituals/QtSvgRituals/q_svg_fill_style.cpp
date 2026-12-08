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
#include <cstring>

//  A QSvgFillStyle that Python can take functions over in. Every QSvgFillStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgFillStyleCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgFillStyleCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgFillStyleCall2)(const void *, int *);
typedef bool (*CuteQSvgFillStyleCall3)(const void *, int *);
class CuteQSvgFillStyle : public QSvgFillStyle {
public:
  using QSvgFillStyle::QSvgFillStyle;
  CuteQSvgFillStyle(const QSvgFillStyle & other) : QSvgFillStyle(other) {}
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

  //  void QSvgFillStyle::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgFillStyleCall0 call = reinterpret_cast<CuteQSvgFillStyleCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
    QSvgFillStyle::apply(p, node, states);
  }

  //  void QSvgFillStyle::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgFillStyleCall1 call = reinterpret_cast<CuteQSvgFillStyleCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
    QSvgFillStyle::revert(p, states);
  }

  //  Type QSvgFillStyle::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgFillStyleCall2 call = reinterpret_cast<CuteQSvgFillStyleCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgFillStyle::type();
  }

  //  bool QSvgStyleProperty::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgFillStyleCall3 call = reinterpret_cast<CuteQSvgFillStyleCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgStyleProperty::isDefault();
  }
};

//  QSvgFillStyle::QSvgFillStyle()
extern "C" Q_DECL_EXPORT
QSvgFillStyle *ritual_ZN13QSvgFillStyleC1Ev() {
  return new CuteQSvgFillStyle();
}

//  QSvgFillStyle::~QSvgFillStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyleD1Ev(QSvgFillStyle *self) {
  delete self;
}

//  void QSvgFillStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgFillStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgFillStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgFillStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgFillStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK13QSvgFillStyle4typeEv(
    const QSvgFillStyle *self) {
  return self->type();
}

//  void QSvgFillStyle::setFillRule(Qt::FillRule f)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyle11setFillRuleEN2Qt8FillRuleE(
    QSvgFillStyle *self,
    Qt::FillRule f) {
  self->setFillRule(f);
}

//  void QSvgFillStyle::setFillOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyle14setFillOpacityEd(
    QSvgFillStyle *self,
    qreal opacity) {
  self->setFillOpacity(opacity);
}

//  void QSvgFillStyle::setPaintServer(QSvgPaintServerSharedPtr paintServer)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyle14setPaintServerESt10shared_ptrI15QSvgPaintServerE(
    QSvgFillStyle *self,
    const QSvgPaintServerSharedPtr *paintServer) {
  self->setPaintServer(*paintServer);
}

//  void QSvgFillStyle::setBrush(QBrush brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyle8setBrushE6QBrush(
    QSvgFillStyle *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  const QBrush &QSvgFillStyle::qbrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK13QSvgFillStyle6qbrushEv(const QSvgFillStyle *self) {
  return new QBrush(self->qbrush());
}

//  qreal QSvgFillStyle::fillOpacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QSvgFillStyle11fillOpacityEv(const QSvgFillStyle *self) {
  return self->fillOpacity();
}

//  Qt::FillRule QSvgFillStyle::fillRule() const
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_ZNK13QSvgFillStyle8fillRuleEv(
    const QSvgFillStyle *self) {
  return self->fillRule();
}

//  QSvgPaintServer *QSvgFillStyle::paintServer() const
extern "C" Q_DECL_EXPORT
QSvgPaintServer *ritual_ZNK13QSvgFillStyle11paintServerEv(
    const QSvgFillStyle *self) {
  return self->paintServer();
}

//  void QSvgFillStyle::setPaintStyleId(const QString &Id)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSvgFillStyle15setPaintStyleIdERK7QString(
    QSvgFillStyle *self,
    const QString *Id) {
  self->setPaintStyleId(*Id);
}

//  QString QSvgFillStyle::paintStyleId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QSvgFillStyle12paintStyleIdEv(
    const QSvgFillStyle *self) {
  return new QString(self->paintStyleId());
}

//  a Python function taken by a CuteQSvgFillStyle, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFillStyle(
    QSvgFillStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFillStyle *>(self)->take(key, call);
}

//  Type QSvgFillStyle::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_own_ZNK13QSvgFillStyle4typeEv(
    const QSvgFillStyle *self) {
  return self->QSvgFillStyle::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSvgFillStyle::QSvgFillStyle(const QSvgFillStyle &other)
extern "C" Q_DECL_EXPORT
QSvgFillStyle *ritual_ZN13QSvgFillStyleC1ERKS_(const QSvgFillStyle *other) {
  return new CuteQSvgFillStyle(*other);
}

//  reads the data member QBrush QSvgFillStyle::m_fill
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_13QSvgFillStyle6m_fill(QSvgFillStyle *self) {
  return &self->m_fill;
}

//  writes the data member QBrush QSvgFillStyle::m_fill
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle6m_fill(
    QSvgFillStyle *self,
    const QBrush *value) {
  self->m_fill = *value;
}

//  reads the data member QBrush QSvgFillStyle::m_oldFill
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_13QSvgFillStyle9m_oldFill(QSvgFillStyle *self) {
  return &self->m_oldFill;
}

//  writes the data member QBrush QSvgFillStyle::m_oldFill
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle9m_oldFill(
    QSvgFillStyle *self,
    const QBrush *value) {
  self->m_oldFill = *value;
}

//  reads the data member Qt::FillRule QSvgFillStyle::m_fillRule
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_get_13QSvgFillStyle10m_fillRule(QSvgFillStyle *self) {
  return self->m_fillRule;
}

//  writes the data member Qt::FillRule QSvgFillStyle::m_fillRule
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle10m_fillRule(
    QSvgFillStyle *self,
    Qt::FillRule value) {
  self->m_fillRule = value;
}

//  reads the data member Qt::FillRule QSvgFillStyle::m_oldFillRule
extern "C" Q_DECL_EXPORT
Qt::FillRule ritual_get_13QSvgFillStyle13m_oldFillRule(QSvgFillStyle *self) {
  return self->m_oldFillRule;
}

//  writes the data member Qt::FillRule QSvgFillStyle::m_oldFillRule
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle13m_oldFillRule(
    QSvgFillStyle *self,
    Qt::FillRule value) {
  self->m_oldFillRule = value;
}

//  reads the data member qreal QSvgFillStyle::m_fillOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QSvgFillStyle13m_fillOpacity(QSvgFillStyle *self) {
  return self->m_fillOpacity;
}

//  writes the data member qreal QSvgFillStyle::m_fillOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle13m_fillOpacity(
    QSvgFillStyle *self,
    qreal value) {
  self->m_fillOpacity = value;
}

//  reads the data member qreal QSvgFillStyle::m_oldFillOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QSvgFillStyle16m_oldFillOpacity(QSvgFillStyle *self) {
  return self->m_oldFillOpacity;
}

//  writes the data member qreal QSvgFillStyle::m_oldFillOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle16m_oldFillOpacity(
    QSvgFillStyle *self,
    qreal value) {
  self->m_oldFillOpacity = value;
}

//  reads the data member QString QSvgFillStyle::m_paintStyleId
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QSvgFillStyle14m_paintStyleId(QSvgFillStyle *self) {
  return new QString(self->m_paintStyleId);
}

//  writes the data member QString QSvgFillStyle::m_paintStyleId
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle14m_paintStyleId(
    QSvgFillStyle *self,
    const QString *value) {
  self->m_paintStyleId = *value;
}

//  reads the data member uint QSvgFillStyle::m_fillRuleSet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFillStyle13m_fillRuleSet(QSvgFillStyle *self) {
  return self->m_fillRuleSet;
}

//  writes the data member uint QSvgFillStyle::m_fillRuleSet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle13m_fillRuleSet(
    QSvgFillStyle *self,
    uint value) {
  self->m_fillRuleSet = value;
}

//  reads the data member uint QSvgFillStyle::m_fillOpacitySet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFillStyle16m_fillOpacitySet(QSvgFillStyle *self) {
  return self->m_fillOpacitySet;
}

//  writes the data member uint QSvgFillStyle::m_fillOpacitySet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle16m_fillOpacitySet(
    QSvgFillStyle *self,
    uint value) {
  self->m_fillOpacitySet = value;
}

//  reads the data member uint QSvgFillStyle::m_fillSet
extern "C" Q_DECL_EXPORT
uint ritual_get_13QSvgFillStyle9m_fillSet(QSvgFillStyle *self) {
  return self->m_fillSet;
}

//  writes the data member uint QSvgFillStyle::m_fillSet
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle9m_fillSet(QSvgFillStyle *self, uint value) {
  self->m_fillSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgFillStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSvgFillStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgFillStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->QSvgFillStyle::apply(p, node, *states);
}

//  void QSvgFillStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSvgFillStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgFillStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->QSvgFillStyle::revert(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtSvg/private/qsvgpaintserver_p.h>

//  reads the data member QSvgPaintServerSharedPtr
//      QSvgFillStyle::m_paintServer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSvgPaintServer> *ritual_get_13QSvgFillStyle13m_paintServer(
    QSvgFillStyle *self) {
  return new std::shared_ptr<QSvgPaintServer>(self->m_paintServer);
}

//  writes the data member QSvgPaintServerSharedPtr
//      QSvgFillStyle::m_paintServer
extern "C" Q_DECL_EXPORT
void ritual_set_13QSvgFillStyle13m_paintServer(
    QSvgFillStyle *self,
    const std::shared_ptr<QSvgPaintServer> *value) {
  self->m_paintServer = value ? *value : std::shared_ptr<QSvgPaintServer>();
}

//  a std::shared_ptr<QSvgPaintServer> Python holds (get)
extern "C" Q_DECL_EXPORT
QSvgPaintServer *ritual_get_QSvgFillStyle__ssp_QSvgPaintServer(
    std::shared_ptr<QSvgPaintServer> *self) {
  return self->get();
}

//  a std::shared_ptr<QSvgPaintServer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSvgPaintServer> *ritual_share_QSvgFillStyle__ssp_QSvgPaintServer(
    QSvgPaintServer *self) {
  return new std::shared_ptr<QSvgPaintServer>(self);
}

//  a std::shared_ptr<QSvgPaintServer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSvgFillStyle__ssp_QSvgPaintServer(
    std::shared_ptr<QSvgPaintServer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgFillStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFillStyle() {
  return new QMetaType(QMetaType::fromType<QSvgFillStyle>());
}
