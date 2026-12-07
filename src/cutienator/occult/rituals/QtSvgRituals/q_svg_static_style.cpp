//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSvgStaticStyle::QSvgStaticStyle()
extern "C" Q_DECL_EXPORT
QSvgStaticStyle *ritual_ZN15QSvgStaticStyleC1Ev() {
  return new QSvgStaticStyle();
}

//  QSvgStaticStyle::~QSvgStaticStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStaticStyleD1Ev(QSvgStaticStyle *self) {
  delete self;
}

//  void QSvgStaticStyle::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStaticStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgStaticStyle *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgStaticStyle::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStaticStyle6revertEP8QPainterR15QSvgExtraStates(
    QSvgStaticStyle *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  QSvgStyleProperty *QSvgStaticStyle::property(QSvgStyleProperty::Type
//      type) const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty *ritual_ZNK15QSvgStaticStyle8propertyEN17QSvgStyleProperty4TypeE(
    const QSvgStaticStyle *self,
    QSvgStyleProperty::Type type) {
  return self->property(type);
}

//  bool QSvgStaticStyle::isDefaultProperty(QSvgStyleProperty::Type type)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSvgStaticStyle17isDefaultPropertyEN17QSvgStyleProperty4TypeE(
    const QSvgStaticStyle *self,
    QSvgStyleProperty::Type type) {
  return self->isDefaultProperty(type);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgStaticStyle::appendProperty(QSvgStylePropertyPtr prop)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgStaticStyle14appendPropertyESt10unique_ptrI17QSvgStylePropertySt14default_deleteIS1_EE(
    QSvgStaticStyle *self,
    QSvgStyleProperty *prop) {
  self->appendProperty(std::unique_ptr<QSvgStyleProperty>(prop));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgStaticStyle, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgStaticStyle() {
  return new QMetaType(QMetaType::fromType<QSvgStaticStyle>());
}
