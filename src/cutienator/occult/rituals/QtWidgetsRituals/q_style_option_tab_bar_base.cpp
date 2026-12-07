//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tabbar)
#include <QtWidgets/qstyleoption.h>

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

#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tabbar)
#include <QtCore/qrect.h>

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

#endif  // QT_CONFIG(tabbar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(tabbar)

//  the QMetaType of QStyleOptionTabBarBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionTabBarBase() {
  return new QMetaType(QMetaType::fromType<QStyleOptionTabBarBase>());
}

#endif  // QT_CONFIG(tabbar)
