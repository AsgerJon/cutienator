//  Edited by hand on 2026-11-25: the compiler found no file
//  'QtQuickNativeStyle/QtQuickNativeStyle' in Qt's Linux kit, as Qt
//  builds QtQuickNativeStyle for macOS and Windows only, so the file
//  stands under that condition and includes the header directly.
//  The class is not exported by Qt and has no virtual function: its
//  constructors and copy constructor call functions Qt's library
//  does not offer, so no ritual is written. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtCore/qrect.h>

//  QStyleOptionTabBarBase &QQC2::QStyleOptionTabBarBase::operator=(const
//      QStyleOptionTabBarBase &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTabBarBase *ritual_ZN4QQC222QStyleOptionTabBarBaseaSERKS0_(
    QQC2::QStyleOptionTabBarBase *self,
    const QQC2::QStyleOptionTabBarBase *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QRect QQC2::QStyleOptionTabBarBase::tabBarRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC222QStyleOptionTabBarBase10tabBarRect(
    QQC2::QStyleOptionTabBarBase *self) {
  return &self->tabBarRect;
}

//  writes the data member QRect QQC2::QStyleOptionTabBarBase::tabBarRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionTabBarBase10tabBarRect(
    QQC2::QStyleOptionTabBarBase *self,
    const QRect *value) {
  self->tabBarRect = *value;
}

//  reads the data member QRect QQC2::QStyleOptionTabBarBase::selectedTabRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC222QStyleOptionTabBarBase15selectedTabRect(
    QQC2::QStyleOptionTabBarBase *self) {
  return &self->selectedTabRect;
}

//  writes the data member QRect
//      QQC2::QStyleOptionTabBarBase::selectedTabRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionTabBarBase15selectedTabRect(
    QQC2::QStyleOptionTabBarBase *self,
    const QRect *value) {
  self->selectedTabRect = *value;
}

//  reads the data member bool QQC2::QStyleOptionTabBarBase::documentMode
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC222QStyleOptionTabBarBase12documentMode(
    QQC2::QStyleOptionTabBarBase *self) {
  return self->documentMode;
}

//  writes the data member bool QQC2::QStyleOptionTabBarBase::documentMode
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionTabBarBase12documentMode(
    QQC2::QStyleOptionTabBarBase *self,
    bool value) {
  self->documentMode = value;
}

//  reads the data member QStyleOptionTab::Shape
//      QQC2::QStyleOptionTabBarBase::shape
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab::Shape ritual_get_4QQC222QStyleOptionTabBarBase5shape(
    QQC2::QStyleOptionTabBarBase *self) {
  return self->shape;
}

//  writes the data member QStyleOptionTab::Shape
//      QQC2::QStyleOptionTabBarBase::shape
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionTabBarBase5shape(
    QQC2::QStyleOptionTabBarBase *self,
    QQC2::QStyleOptionTab::Shape value) {
  self->shape = value;
}
