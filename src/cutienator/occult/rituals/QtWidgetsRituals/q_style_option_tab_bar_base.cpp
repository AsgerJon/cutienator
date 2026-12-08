//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tabbar)
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionTabBarBase::QStyleOptionTabBarBase()
extern "C" Q_DECL_EXPORT
QStyleOptionTabBarBase *ritual_ZN22QStyleOptionTabBarBaseC1Ev() {
  return new QStyleOptionTabBarBase();
}

//  QStyleOptionTabBarBase::QStyleOptionTabBarBase(const
//      QStyleOptionTabBarBase &other)
extern "C" Q_DECL_EXPORT
QStyleOptionTabBarBase *ritual_ZN22QStyleOptionTabBarBaseC1ERKS_(
    const QStyleOptionTabBarBase *other) {
  return new QStyleOptionTabBarBase(*other);
}

//  QStyleOptionTabBarBase &QStyleOptionTabBarBase::operator=(const
//      QStyleOptionTabBarBase &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionTabBarBase *ritual_ZN22QStyleOptionTabBarBaseaSERKS_(
    QStyleOptionTabBarBase *self,
    const QStyleOptionTabBarBase *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionTabBarBase::QStyleOptionTabBarBase(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionTabBarBase *ritual_ZN22QStyleOptionTabBarBaseC1Ei(int version) {
  return new QStyleOptionTabBarBase(version);
}

//  QStyleOptionTabBarBase::~QStyleOptionTabBarBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QStyleOptionTabBarBaseD1Ev(QStyleOptionTabBarBase *self) {
  delete self;
}

//  reads the data member QTabBar::Shape QStyleOptionTabBarBase::shape
extern "C" Q_DECL_EXPORT
QTabBar::Shape ritual_get_22QStyleOptionTabBarBase5shape(
    QStyleOptionTabBarBase *self) {
  return self->shape;
}

//  writes the data member QTabBar::Shape QStyleOptionTabBarBase::shape
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionTabBarBase5shape(
    QStyleOptionTabBarBase *self,
    QTabBar::Shape value) {
  self->shape = value;
}

//  reads the data member QRect QStyleOptionTabBarBase::tabBarRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_22QStyleOptionTabBarBase10tabBarRect(
    QStyleOptionTabBarBase *self) {
  return &self->tabBarRect;
}

//  writes the data member QRect QStyleOptionTabBarBase::tabBarRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionTabBarBase10tabBarRect(
    QStyleOptionTabBarBase *self,
    const QRect *value) {
  self->tabBarRect = *value;
}

//  reads the data member QRect QStyleOptionTabBarBase::selectedTabRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_22QStyleOptionTabBarBase15selectedTabRect(
    QStyleOptionTabBarBase *self) {
  return &self->selectedTabRect;
}

//  writes the data member QRect QStyleOptionTabBarBase::selectedTabRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionTabBarBase15selectedTabRect(
    QStyleOptionTabBarBase *self,
    const QRect *value) {
  self->selectedTabRect = *value;
}

//  reads the data member bool QStyleOptionTabBarBase::documentMode
extern "C" Q_DECL_EXPORT
bool ritual_get_22QStyleOptionTabBarBase12documentMode(
    QStyleOptionTabBarBase *self) {
  return self->documentMode;
}

//  writes the data member bool QStyleOptionTabBarBase::documentMode
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionTabBarBase12documentMode(
    QStyleOptionTabBarBase *self,
    bool value) {
  self->documentMode = value;
}

//  the QMetaType of QStyleOptionTabBarBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionTabBarBase() {
  return new QMetaType(QMetaType::fromType<QStyleOptionTabBarBase>());
}

#endif  // QT_CONFIG(tabbar)
