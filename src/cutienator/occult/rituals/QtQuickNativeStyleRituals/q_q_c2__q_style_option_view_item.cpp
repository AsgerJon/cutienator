//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the includes of the headers
//  'QtQuickNativeStyle/qtquicknativestyleexports.h' and
//  'QtQuickNativeStyle/QtQuickNativeStyle' are taken out, no Qt
//  installs them. Qt builds the part for macOS and Windows only
//  (quickcontrols2-macos, quickcontrols2-windows), so the whole file
//  stands under that condition as well as under the 'quick_itemview'
//  of the class. Kept as it is when the generator runs again.
//  Edited again on 2026-11-29: the rituals added at the end (phase 2)
//  stand under the same condition, with the code of Qt's they need,
//  which Qt's library offers under no name, taken from Qt's source.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#if QT_CONFIG(quick_itemview)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // QT_CONFIG(quick_itemview)
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#if QT_CONFIG(quick_itemview)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtCore/qsize.h>
#include <QtGui/qfont.h>
#include <QtCore/qlocale.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtGui/qicon.h>
#include <QtCore/qstring.h>
#include <QtGui/qbrush.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 16, as _ZN4QQC212QStyleOptionC2Eii
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::QStyleOption(int version, int type)
    : version(version), type(type), state(QStyle::State_None),
      direction(QGuiApplication::layoutDirection()), fontMetrics(QFont()),
      styleObject(nullptr), control(nullptr), window(nullptr)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 27, as _ZN4QQC212QStyleOptionD2Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::~QStyleOption()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 47, as _ZN4QQC212QStyleOptionaSERKS0_
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption &QStyleOption::operator=(const QStyleOption &other)
{
    control = other.control;
    window = other.window;
    state = other.state;
    direction = other.direction;
    rect = other.rect;
    fontMetrics = other.fontMetrics;
    palette = other.palette;
    styleObject = other.styleObject;
    return *this;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 433, as _ZN4QQC220QStyleOptionViewItemC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
#if QT_CONFIG(quick_itemview)
namespace QQC2 {
inline QStyleOptionViewItem::QStyleOptionViewItem()
    : QStyleOption(Version, SO_ViewItem),
      displayAlignment(Qt::AlignLeft), decorationAlignment(Qt::AlignLeft),
      textElideMode(Qt::ElideMiddle), decorationPosition(Left),
      showDecorationSelected(false), features(None),
      checkState(Qt::Unchecked), viewItemPosition(QStyleOptionViewItem::Invalid)
{
}
}  // namespace QQC2
#endif  // QT_CONFIG(quick_itemview)
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 442, as _ZN4QQC220QStyleOptionViewItemC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
#if QT_CONFIG(quick_itemview)
namespace QQC2 {
inline QStyleOptionViewItem::QStyleOptionViewItem(int versionIn)
    : QStyleOption(versionIn, SO_ViewItem),
      displayAlignment(Qt::AlignLeft), decorationAlignment(Qt::AlignLeft),
      textElideMode(Qt::ElideMiddle), decorationPosition(Left),
      showDecorationSelected(false), features(None),
      checkState(Qt::Unchecked), viewItemPosition(QStyleOptionViewItem::Invalid)
{
}
}  // namespace QQC2
#endif  // QT_CONFIG(quick_itemview)
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionViewItem &QQC2::QStyleOptionViewItem::operator=(const
//      QStyleOptionViewItem &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionViewItem *ritual_ZN4QQC220QStyleOptionViewItemaSERKS0_(
    QQC2::QStyleOptionViewItem *self,
    const QQC2::QStyleOptionViewItem *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member Qt::Alignment
//      QQC2::QStyleOptionViewItem::displayAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionViewItem16displayAlignment(
    QQC2::QStyleOptionViewItem *self) {
  return static_cast<int>(self->displayAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQC2::QStyleOptionViewItem::displayAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem16displayAlignment(
    QQC2::QStyleOptionViewItem *self,
    int value) {
  self->displayAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member Qt::Alignment
//      QQC2::QStyleOptionViewItem::decorationAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionViewItem19decorationAlignment(
    QQC2::QStyleOptionViewItem *self) {
  return static_cast<int>(self->decorationAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQC2::QStyleOptionViewItem::decorationAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem19decorationAlignment(
    QQC2::QStyleOptionViewItem *self,
    int value) {
  self->decorationAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member Qt::TextElideMode
//      QQC2::QStyleOptionViewItem::textElideMode
extern "C" Q_DECL_EXPORT
Qt::TextElideMode ritual_get_4QQC220QStyleOptionViewItem13textElideMode(
    QQC2::QStyleOptionViewItem *self) {
  return self->textElideMode;
}

//  writes the data member Qt::TextElideMode
//      QQC2::QStyleOptionViewItem::textElideMode
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem13textElideMode(
    QQC2::QStyleOptionViewItem *self,
    Qt::TextElideMode value) {
  self->textElideMode = value;
}

//  reads the data member Position
//      QQC2::QStyleOptionViewItem::decorationPosition
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionViewItem::Position ritual_get_4QQC220QStyleOptionViewItem18decorationPosition(
    QQC2::QStyleOptionViewItem *self) {
  return self->decorationPosition;
}

//  writes the data member Position
//      QQC2::QStyleOptionViewItem::decorationPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem18decorationPosition(
    QQC2::QStyleOptionViewItem *self,
    QQC2::QStyleOptionViewItem::Position value) {
  self->decorationPosition = value;
}

//  reads the data member QSize QQC2::QStyleOptionViewItem::decorationSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC220QStyleOptionViewItem14decorationSize(
    QQC2::QStyleOptionViewItem *self) {
  return &self->decorationSize;
}

//  writes the data member QSize QQC2::QStyleOptionViewItem::decorationSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem14decorationSize(
    QQC2::QStyleOptionViewItem *self,
    const QSize *value) {
  self->decorationSize = *value;
}

//  reads the data member QFont QQC2::QStyleOptionViewItem::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_4QQC220QStyleOptionViewItem4font(
    QQC2::QStyleOptionViewItem *self) {
  return &self->font;
}

//  writes the data member QFont QQC2::QStyleOptionViewItem::font
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem4font(
    QQC2::QStyleOptionViewItem *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member bool
//      QQC2::QStyleOptionViewItem::showDecorationSelected
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionViewItem22showDecorationSelected(
    QQC2::QStyleOptionViewItem *self) {
  return self->showDecorationSelected;
}

//  writes the data member bool
//      QQC2::QStyleOptionViewItem::showDecorationSelected
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem22showDecorationSelected(
    QQC2::QStyleOptionViewItem *self,
    bool value) {
  self->showDecorationSelected = value;
}

//  reads the data member ViewItemFeatures
//      QQC2::QStyleOptionViewItem::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionViewItem8features(
    QQC2::QStyleOptionViewItem *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ViewItemFeatures
//      QQC2::QStyleOptionViewItem::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem8features(
    QQC2::QStyleOptionViewItem *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionViewItem::ViewItemFeature>::fromInt(value);
}

//  reads the data member QLocale QQC2::QStyleOptionViewItem::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_4QQC220QStyleOptionViewItem6locale(
    QQC2::QStyleOptionViewItem *self) {
  return &self->locale;
}

//  writes the data member QLocale QQC2::QStyleOptionViewItem::locale
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem6locale(
    QQC2::QStyleOptionViewItem *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member QModelIndex QQC2::QStyleOptionViewItem::index
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_4QQC220QStyleOptionViewItem5index(
    QQC2::QStyleOptionViewItem *self) {
  return &self->index;
}

//  writes the data member QModelIndex QQC2::QStyleOptionViewItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem5index(
    QQC2::QStyleOptionViewItem *self,
    const QModelIndex *value) {
  self->index = *value;
}

//  reads the data member Qt::CheckState
//      QQC2::QStyleOptionViewItem::checkState
extern "C" Q_DECL_EXPORT
Qt::CheckState ritual_get_4QQC220QStyleOptionViewItem10checkState(
    QQC2::QStyleOptionViewItem *self) {
  return self->checkState;
}

//  writes the data member Qt::CheckState
//      QQC2::QStyleOptionViewItem::checkState
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem10checkState(
    QQC2::QStyleOptionViewItem *self,
    Qt::CheckState value) {
  self->checkState = value;
}

//  reads the data member QIcon QQC2::QStyleOptionViewItem::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC220QStyleOptionViewItem4icon(
    QQC2::QStyleOptionViewItem *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionViewItem::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem4icon(
    QQC2::QStyleOptionViewItem *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QString QQC2::QStyleOptionViewItem::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionViewItem4text(
    QQC2::QStyleOptionViewItem *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionViewItem::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem4text(
    QQC2::QStyleOptionViewItem *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member ViewItemPosition
//      QQC2::QStyleOptionViewItem::viewItemPosition
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionViewItem::ViewItemPosition ritual_get_4QQC220QStyleOptionViewItem16viewItemPosition(
    QQC2::QStyleOptionViewItem *self) {
  return self->viewItemPosition;
}

//  writes the data member ViewItemPosition
//      QQC2::QStyleOptionViewItem::viewItemPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem16viewItemPosition(
    QQC2::QStyleOptionViewItem *self,
    QQC2::QStyleOptionViewItem::ViewItemPosition value) {
  self->viewItemPosition = value;
}

//  reads the data member QBrush QQC2::QStyleOptionViewItem::backgroundBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_4QQC220QStyleOptionViewItem15backgroundBrush(
    QQC2::QStyleOptionViewItem *self) {
  return &self->backgroundBrush;
}

//  writes the data member QBrush QQC2::QStyleOptionViewItem::backgroundBrush
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionViewItem15backgroundBrush(
    QQC2::QStyleOptionViewItem *self,
    const QBrush *value) {
  self->backgroundBrush = *value;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#if QT_CONFIG(quick_itemview)

//  QQC2::QStyleOptionViewItem::QStyleOptionViewItem()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionViewItem *ritual_ZN4QQC220QStyleOptionViewItemC1Ev() {
  return new QQC2::QStyleOptionViewItem();
}

//  QQC2::QStyleOptionViewItem::QStyleOptionViewItem(const
//      QStyleOptionViewItem &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionViewItem *ritual_ZN4QQC220QStyleOptionViewItemC1ERKS0_(
    const QQC2::QStyleOptionViewItem *other) {
  return new QQC2::QStyleOptionViewItem(*other);
}

//  QQC2::QStyleOptionViewItem::QStyleOptionViewItem(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionViewItem *ritual_ZN4QQC220QStyleOptionViewItemC1Ei(
    int version) {
  return new QQC2::QStyleOptionViewItem(version);
}

//  QQC2::QStyleOptionViewItem::~QStyleOptionViewItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC220QStyleOptionViewItemD1Ev(
    QQC2::QStyleOptionViewItem *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
