//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qaccessiblequicklistview_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qaccessiblequicklistview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#endif
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <cstring>

//  Only a class built on QAccessibleQuickListView may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAccessibleQuickListView : QAccessibleQuickListView {
  using QAccessibleQuickListView::interface_cast;
};

//  A QAccessibleQuickListView that Python can take functions over in. Every QAccessibleQuickListView
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef const QSizeF * (*CuteQAccessibleQuickListViewCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QPointF * (*CuteQAccessibleQuickListViewCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QSizeF * (*CuteQAccessibleQuickListViewCall2)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleQuickListViewCall3)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall4)(const void *, const QPointF *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickListViewCall5)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleQuickListViewCall6)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickListViewCall7)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleQuickListViewCall8)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickListViewCall9)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickListViewCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickListViewCall11)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickListViewCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickListViewCall13)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QAccessible::State * (*CuteQAccessibleQuickListViewCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickListViewCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall16)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall17)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleQuickListViewCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall19)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleQuickListViewCall20)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickListViewCall21)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall22)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickListViewCall23)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickListViewCall24)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickListViewCall25)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall26)(const void *, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickListViewCall27)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall28)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall29)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall30)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickListViewCall31)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall32)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall33)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall34)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall35)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall36)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickListViewCall37)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleQuickListViewCall38)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleQuickListViewCall39)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall40)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall41)(const void *, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleQuickListViewCall42)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleQuickListViewCall43)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickListViewCall44)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleQuickListViewCall45)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleQuickListViewCall46)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleQuickListViewCall47)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleQuickListViewCall48)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall49)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleQuickListViewCall50)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleQuickListView : public QAccessibleQuickListView {
public:
  using QAccessibleQuickListView::QAccessibleQuickListView;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK28QAccessibleViewportInterface11contentSizeEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK28QAccessibleViewportInterface8positionEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK28QAccessibleViewportInterface12viewportSizeEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK28QAccessibleViewportInterface9isIndexedEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN28QAccessibleViewportInterface11setPositionE7QPointF")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12currentValueEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN25QAccessibleValueInterface15setCurrentValueERK8QVariant")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12maximumValueEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12minimumValueEv")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface15minimumStepSizeEv")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface9selectionEiPiS0_")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14selectionCountEv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12addSelectionEii")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface15removeSelectionEi")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12setSelectionEiii")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14cursorPositionEv")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17setCursorPositionEi")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface4textEii")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface16textBeforeOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface15textAfterOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface12textAtOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14characterCountEv")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13characterRectEi")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13offsetAtPointERK6QPoint")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17scrollToSubstringEii")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface10attributesEiPiS0_")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  QSizeF QAccessibleQuickListView::contentSize() const
  QSizeF contentSize() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall0 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall0>(taken[0]);
      const QSizeF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickListView::contentSize();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QPointF QAccessibleQuickListView::position() const
  QPointF position() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall1 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall1>(taken[1]);
      const QPointF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickListView::position();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QSizeF QAccessibleQuickListView::viewportSize() const
  QSizeF viewportSize() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall2 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall2>(taken[2]);
      const QSizeF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickListView::viewportSize();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleQuickListView::isIndexed() const
  bool isIndexed() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall3 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickListView::isIndexed();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickListView::setPosition(QPointF position)
  void setPosition(QPointF position) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall4 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall4>(taken[4]);
      cuteCall(this, &position, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickListView::setPosition(position);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void
  //      *QAccessibleQuickListView::interface_cast(QAccessible::InterfaceT
  //      ype t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall5 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleQuickListView::interface_cast(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleQuickItem::isValid() const
  bool isValid() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall6 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleQuickItem::window() const
  QWindow *window() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall7 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleQuickItem::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleQuickItem::rect() const
  QRect rect() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall8 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall9 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleQuickItem::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleQuickItem::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall10 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleQuickItem::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleQuickItem::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall11 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleQuickItem::child(index);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::childCount() const
  int childCount() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall12 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall13 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall13>(taken[13]);
      int cuteGiven = cuteCall(this, iface, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::indexOfChild(iface);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::State QAccessibleQuickItem::state() const
  QAccessible::State state() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall14 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall14>(taken[14]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::state();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleQuickItem::role() const
  QAccessible::Role role() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall15 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleQuickItem::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleQuickItem::text(QAccessible::Text a0) const
  QString text(QAccessible::Text a0) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall16 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall17 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall17>(taken[17]);
      cuteCall(this, static_cast<int>(a0), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::setText(a0, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleQuickItem::actionNames() const
  QStringList actionNames() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall18 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall18>(taken[18]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall19 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall20 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall20>(taken[20]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::currentValue() const
  QVariant currentValue() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall21 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall21>(taken[21]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::currentValue();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::setCurrentValue(const QVariant &value)
  void setCurrentValue(const QVariant &value) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall22 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall22>(taken[22]);
      cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::setCurrentValue(value);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::maximumValue() const
  QVariant maximumValue() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall23 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall23>(taken[23]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::maximumValue();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::minimumValue() const
  QVariant minimumValue() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall24 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall24>(taken[24]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::minimumValue();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleQuickItem::minimumStepSize() const
  QVariant minimumStepSize() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall25 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall26 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall26>(taken[26]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::selection(selectionIndex, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::selectionCount() const
  int selectionCount() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall27 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall28 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall28>(taken[28]);
      cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::addSelection(startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::removeSelection(int selectionIndex)
  void removeSelection(int selectionIndex) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall29 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall30 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall30>(taken[30]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleQuickItem::setSelection(selectionIndex, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::cursorPosition() const
  int cursorPosition() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall31 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall31>(taken[31]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::cursorPosition();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::setCursorPosition(int position)
  void setCursorPosition(int position) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall32 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall33 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall34 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall35 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall36 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall36>(taken[36]);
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
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall37 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall37>(taken[37]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::characterCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleQuickItem::characterRect(int a0) const
  QRect characterRect(int a0) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall38 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall38>(taken[38]);
      const QRect * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::characterRect(a0);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleQuickItem::offsetAtPoint(const QPoint &a0) const
  int offsetAtPoint(const QPoint &a0) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall39 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall39>(taken[39]);
      int cuteGiven = cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleQuickItem::offsetAtPoint(a0);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleQuickItem::scrollToSubstring(int a0, int a1)
  void scrollToSubstring(int a0, int a1) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall40 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall40>(taken[40]);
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
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall41 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall41>(taken[41]);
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
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall42 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall42>(taken[42]);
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
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall43 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall43>(taken[43]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleQuickItem::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall44 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall44>(taken[44]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleInterface::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall45 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall45>(taken[45]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleInterface::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall46 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall46>(taken[46]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall47 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall47>(taken[47]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall48 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall48>(taken[48]);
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
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall49 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall49>(taken[49]);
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
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQAccessibleQuickListViewCall50 cuteCall = reinterpret_cast<CuteQAccessibleQuickListViewCall50>(taken[50]);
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

//  QAccessibleQuickListView::QAccessibleQuickListView(QQuickListView
//      *listView)
extern "C" Q_DECL_EXPORT
QAccessibleQuickListView *ritual_ZN24QAccessibleQuickListViewC1EP14QQuickListView(
    QQuickListView *listView) {
  return new CuteQAccessibleQuickListView(listView);
}

//  QSizeF QAccessibleQuickListView::contentSize() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK24QAccessibleQuickListView11contentSizeEv(
    const QAccessibleQuickListView *self) {
  return new QSizeF(self->contentSize());
}

//  QPointF QAccessibleQuickListView::position() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK24QAccessibleQuickListView8positionEv(
    const QAccessibleQuickListView *self) {
  return new QPointF(self->position());
}

//  QSizeF QAccessibleQuickListView::viewportSize() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK24QAccessibleQuickListView12viewportSizeEv(
    const QAccessibleQuickListView *self) {
  return new QSizeF(self->viewportSize());
}

//  bool QAccessibleQuickListView::isIndexed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QAccessibleQuickListView9isIndexedEv(
    const QAccessibleQuickListView *self) {
  return self->isIndexed();
}

//  void QAccessibleQuickListView::setPosition(QPointF position)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAccessibleQuickListView11setPositionE7QPointF(
    QAccessibleQuickListView *self,
    const QPointF *position) {
  self->setPosition(*position);
}

//  QQuickListView *QAccessibleQuickListView::listView() const
extern "C" Q_DECL_EXPORT
QQuickListView *ritual_ZNK24QAccessibleQuickListView8listViewEv(
    const QAccessibleQuickListView *self) {
  return self->listView();
}

//  void *QAccessibleQuickListView::interface_cast(QAccessible::InterfaceType
//      t)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QAccessibleQuickListView14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleQuickListView *self,
    QAccessible::InterfaceType t) {
  return self->interface_cast(t);
}

//  QAccessibleQuickListView as the QAccessibleViewportInterface it is built
//      on
extern "C" Q_DECL_EXPORT
QAccessibleViewportInterface *ritual_cast_QAccessibleQuickListView_QAccessibleViewportInterface(
    QAccessibleQuickListView *self) {
  return static_cast<QAccessibleViewportInterface *>(self);
}

//  a Python function taken by a CuteQAccessibleQuickListView, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleQuickListView(
    QAccessibleQuickListView *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleQuickListView *>(self)->take(key, call);
}

//  QSizeF QAccessibleQuickListView::contentSize() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK24QAccessibleQuickListView11contentSizeEv(
    const QAccessibleQuickListView *self) {
  return new QSizeF(self->QAccessibleQuickListView::contentSize());
}

//  QPointF QAccessibleQuickListView::position() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK24QAccessibleQuickListView8positionEv(
    const QAccessibleQuickListView *self) {
  return new QPointF(self->QAccessibleQuickListView::position());
}

//  QSizeF QAccessibleQuickListView::viewportSize() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZNK24QAccessibleQuickListView12viewportSizeEv(
    const QAccessibleQuickListView *self) {
  return new QSizeF(self->QAccessibleQuickListView::viewportSize());
}

//  bool QAccessibleQuickListView::isIndexed() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK24QAccessibleQuickListView9isIndexedEv(
    const QAccessibleQuickListView *self) {
  return self->QAccessibleQuickListView::isIndexed();
}

//  void QAccessibleQuickListView::setPosition(QPointF position)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QAccessibleQuickListView11setPositionE7QPointF(
    QAccessibleQuickListView *self,
    const QPointF *position) {
  self->QAccessibleQuickListView::setPosition(*position);
}

//  void *QAccessibleQuickListView::interface_cast(QAccessible::InterfaceType
//      t)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QAccessibleQuickListView14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleQuickListView *self,
    QAccessible::InterfaceType t) {
  return static_cast<OwnQAccessibleQuickListView *>(self)->OwnQAccessibleQuickListView::interface_cast(
      t);
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleQuickListView, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleQuickListView() {
  return new QMetaType(QMetaType::fromType<QAccessibleQuickListView>());
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
