//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qaccessiblequickpopupitem_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(accessibility)
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qaccessiblequickpopupitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qaccessible.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qpoint.h>
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qaccessiblequickpopupitem_p.h>
#include <QtQuickTemplates2/private/qquickpopup_p.h>
#include <QtQuickTemplates2/private/qquickpopupitem_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickpopupitem.cpp, line 15, as _ZNK25QAccessibleQuickPopupItem5stateEv
inline QAccessible::State QAccessibleQuickPopupItem::state() const
{
    QAccessible::State state = QAccessibleQuickItem::state();

    QQuickPopup *popup = qobject_cast<QQuickPopup *>(object()->parent());
    if (popup)
        state.modal = popup->isModal();

    return state;
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickpopupitem.cpp, line 10, as _ZN25QAccessibleQuickPopupItemC1EP15QQuickPopupItem
inline QAccessibleQuickPopupItem::QAccessibleQuickPopupItem(QQuickPopupItem *popupItem)
    : QAccessibleQuickItem(popupItem)
{
}
//  -----------------------------------------------------------------------

//  A QAccessibleQuickPopupItem that Python can take functions over in. Every QAccessibleQuickPopupItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef const QAccessible::State * (*CuteQAccessibleQuickPopupItemCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleQuickPopupItemCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickPopupItemCall2)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleQuickPopupItemCall3)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickPopupItemCall4)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickPopupItemCall5)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickPopupItemCall6)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickPopupItemCall7)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickPopupItemCall8)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickPopupItemCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall10)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall11)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleQuickPopupItemCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall13)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleQuickPopupItemCall14)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickPopupItemCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall16)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickPopupItemCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickPopupItemCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickPopupItemCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall20)(const void *, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickPopupItemCall21)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall22)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall23)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall24)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickPopupItemCall25)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall26)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall27)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall28)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall29)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall30)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickPopupItemCall31)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleQuickPopupItemCall32)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickPopupItemCall33)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall34)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall35)(const void *, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleQuickPopupItemCall36)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickPopupItemCall37)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickPopupItemCall38)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickPopupItemCall39)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickPopupItemCall40)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleQuickPopupItemCall41)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleQuickPopupItemCall42)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickPopupItemCall43)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall44)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickPopupItemCall45)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleQuickPopupItem : public QAccessibleQuickPopupItem {
public:
  using QAccessibleQuickPopupItem::QAccessibleQuickPopupItem;
  void *taken[46] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12currentValueEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN25QAccessibleValueInterface15setCurrentValueERK8QVariant")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12maximumValueEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12minimumValueEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface15minimumStepSizeEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface9selectionEiPiS0_")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14selectionCountEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12addSelectionEii")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface15removeSelectionEi")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12setSelectionEiii")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14cursorPositionEv")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17setCursorPositionEi")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface4textEii")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface16textBeforeOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface15textAfterOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface12textAtOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14characterCountEv")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13characterRectEi")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13offsetAtPointERK6QPoint")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17scrollToSubstringEii")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface10attributesEiPiS0_")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::State QAccessibleQuickPopupItem::state() const
  QAccessible::State state() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall0 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall0>(taken[0]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickPopupItem::state();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleQuickItem::isValid() const
  bool isValid() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall1 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleQuickItem::window() const
  QWindow *window() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall2 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleQuickItem::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleQuickItem::rect() const
  QRect rect() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall3 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall3>(taken[3]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleQuickItem::childAt(int x, int y)
  //      const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall4 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleQuickItem::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleQuickItem::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall5 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleQuickItem::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleQuickItem::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall6 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleQuickItem::child(index);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::childCount() const
  int childCount() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall7 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::childCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::indexOfChild(const QAccessibleInterface
  //      *iface) const
  int indexOfChild(const QAccessibleInterface *iface) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall8 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall8>(taken[8]);
      int cuteGiven = cuteCall(this, iface, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::indexOfChild(iface);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleQuickItem::role() const
  QAccessible::Role role() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall9 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleQuickItem::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleQuickItem::text(QAccessible::Text a0) const
  QString text(QAccessible::Text a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall10 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall10>(taken[10]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleQuickItem::text(a0);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::setText(QAccessible::Text a0, const
  //      QString &text)
  void setText(QAccessible::Text a0, const QString &text) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall11 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall11>(taken[11]);
      cuteCall(this, static_cast<int>(a0), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::setText(a0, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleQuickItem::actionNames() const
  QStringList actionNames() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall12 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall12>(taken[12]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall13 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall13>(taken[13]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::doAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleQuickItem::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall14 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall14>(taken[14]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::currentValue() const
  QVariant currentValue() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall15 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall15>(taken[15]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::currentValue();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::setCurrentValue(const QVariant &value)
  void setCurrentValue(const QVariant &value) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall16 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall16>(taken[16]);
      cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::setCurrentValue(value);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::maximumValue() const
  QVariant maximumValue() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall17 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall17>(taken[17]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::maximumValue();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::minimumValue() const
  QVariant minimumValue() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall18 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall18>(taken[18]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::minimumValue();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::minimumStepSize() const
  QVariant minimumStepSize() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall19 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall19>(taken[19]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::minimumStepSize();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::selection(int selectionIndex, int
  //      *startOffset, int *endOffset) const
  void selection(
      int selectionIndex,
      int *startOffset,
      int *endOffset) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall20 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall20>(taken[20]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::selection(selectionIndex, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::selectionCount() const
  int selectionCount() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall21 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall21>(taken[21]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::selectionCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::addSelection(int startOffset, int
  //      endOffset)
  void addSelection(int startOffset, int endOffset) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall22 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall22>(taken[22]);
      cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::addSelection(startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::removeSelection(int selectionIndex)
  void removeSelection(int selectionIndex) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall23 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall23>(taken[23]);
      cuteCall(this, selectionIndex, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::removeSelection(selectionIndex);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::setSelection(int selectionIndex, int
  //      startOffset, int endOffset)
  void setSelection(
      int selectionIndex,
      int startOffset,
      int endOffset) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall24 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall24>(taken[24]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::setSelection(selectionIndex, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::cursorPosition() const
  int cursorPosition() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall25 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall25>(taken[25]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::cursorPosition();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::setCursorPosition(int position)
  void setCursorPosition(int position) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall26 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall26>(taken[26]);
      cuteCall(this, position, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::setCursorPosition(position);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleQuickItem::text(int startOffset, int endOffset)
  //      const
  QString text(int startOffset, int endOffset) const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall27 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall27>(taken[27]);
      QString * cuteGiven = cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleQuickItem::text(startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleQuickItem::textBeforeOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textBeforeOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall28 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall28>(taken[28]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleQuickItem::textBeforeOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleQuickItem::textAfterOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textAfterOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall29 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall29>(taken[29]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleQuickItem::textAfterOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleQuickItem::textAtOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textAtOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall30 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall30>(taken[30]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleQuickItem::textAtOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::characterCount() const
  int characterCount() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall31 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall31>(taken[31]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::characterCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleQuickItem::characterRect(int a0) const
  QRect characterRect(int a0) const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall32 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall32>(taken[32]);
      const QRect * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::characterRect(a0);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::offsetAtPoint(const QPoint &a0) const
  int offsetAtPoint(const QPoint &a0) const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall33 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall33>(taken[33]);
      int cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::offsetAtPoint(a0);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::scrollToSubstring(int a0, int a1)
  void scrollToSubstring(int a0, int a1) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall34 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall34>(taken[34]);
      cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::scrollToSubstring(a0, a1);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleQuickItem::attributes(int a0, int *startOffset,
  //      int *endOffset) const
  QString attributes(
      int a0,
      int *startOffset,
      int *endOffset) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall35 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall35>(taken[35]);
      QString * cuteGiven = cuteCall(this, a0, startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleQuickItem::attributes(a0, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessible::Attribute> QAccessibleQuickItem::attributeKeys()
  //      const
  QList<QAccessible::Attribute> attributeKeys() const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall36 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall36>(taken[36]);
      const QList<QAccessible::Attribute> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::attributeKeys();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::attributeValue(QAccessible::Attribute
  //      key) const
  QVariant attributeValue(QAccessible::Attribute key) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall37 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall37>(taken[37]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void *QAccessibleQuickItem::interface_cast(QAccessible::InterfaceType
  //      t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall38 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall38>(taken[38]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleQuickItem::interface_cast(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall39 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall39>(taken[39]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleInterface::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall40 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleInterface::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall41 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall41>(taken[41]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall42 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall42>(taken[42]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall43 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall43>(taken[43]);
      cuteCall(this, id, data, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleInterface::virtual_hook(id, data);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionName(const QString
  //      &name) const
  QString localizedActionName(const QString &name) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall44 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall44>(taken[44]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionName(name);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionDescription(const
  //      QString &name) const
  QString localizedActionDescription(const QString &name) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickPopupItemCall45 cuteCall = reinterpret_cast<CuteQAccessibleQuickPopupItemCall45>(taken[45]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionDescription(name);
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleQuickPopupItem::QAccessibleQuickPopupItem(QQuickPopupItem
//      *popupItem)
extern "C" Q_DECL_EXPORT
QAccessibleQuickPopupItem *ritual_ZN25QAccessibleQuickPopupItemC1EP15QQuickPopupItem(
    QQuickPopupItem *popupItem) {
  return new CuteQAccessibleQuickPopupItem(popupItem);
}

//  QAccessible::State QAccessibleQuickPopupItem::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK25QAccessibleQuickPopupItem5stateEv(
    const QAccessibleQuickPopupItem *self) {
  return new QAccessible::State(self->state());
}

//  a Python function taken by a CuteQAccessibleQuickPopupItem, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleQuickPopupItem(
    QAccessibleQuickPopupItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleQuickPopupItem *>(self)->take(key, call);
}

//  QAccessible::State QAccessibleQuickPopupItem::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK25QAccessibleQuickPopupItem5stateEv(
    const QAccessibleQuickPopupItem *self) {
  return new QAccessible::State(self->QAccessibleQuickPopupItem::state());
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleQuickPopupItem, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleQuickPopupItem() {
  return new QMetaType(QMetaType::fromType<QAccessibleQuickPopupItem>());
}

#endif  // QT_CONFIG(accessibility)
