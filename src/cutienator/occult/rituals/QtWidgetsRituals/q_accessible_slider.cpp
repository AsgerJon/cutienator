//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/rangecontrols_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/rangecontrols_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qrect.h>
#include <QtGui/qaccessible.h>
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/rangecontrols_p.h>
#if QT_CONFIG(slider)
#include <QtWidgets/qslider.h>
#endif
#if QT_CONFIG(dial)
#include <QtWidgets/qdial.h>
#endif
#if QT_CONFIG(spinbox)
#include <QtWidgets/qspinbox.h>
#endif
#if QT_CONFIG(scrollbar)
#include <QtWidgets/qscrollbar.h>
#endif
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qdebug.h>
#include <QtCore/qglobal.h>
#if QT_CONFIG(lineedit)
#include <QtWidgets/qlineedit.h>
#endif
#include <QtCore/qmath.h>
#include <QtGui/private/qmath_p.h>
#include <QtWidgets/private/simplewidgets_p.h> // let spinbox use line edit's interface
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/widgets/accessible/rangecontrols.cpp, line 357, as _ZN25QAccessibleAbstractSlider14interface_castEN11QAccessible13InterfaceTypeE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline void *QAccessibleAbstractSlider::interface_cast(QAccessible::InterfaceType t)
{
    if (t == QAccessible::ValueInterface)
        return static_cast<QAccessibleValueInterface*>(this);
    return QAccessibleWidgetV2::interface_cast(t);
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 385, as _ZN25QAccessibleAbstractSlider15setCurrentValueERK8QVariant
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline void QAccessibleAbstractSlider::setCurrentValue(const QVariant &value)
{
    abstractSlider()->setValue(value.toInt());
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 351, as _ZN25QAccessibleAbstractSliderC2EP7QWidgetN11QAccessible4RoleE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QAccessibleAbstractSlider::QAccessibleAbstractSlider(QWidget *w, QAccessible::Role r)
    : QAccessibleWidgetV2(w, r)
{
    Q_ASSERT(qobject_cast<QAbstractSlider *>(w));
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 343, as _ZNK17QAccessibleSlider4textEN11QAccessible4TextE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QString QAccessibleSlider::text(QAccessible::Text t) const
{
    if (t == QAccessible::Value)
        return QString::number(slider()->value());

    return QAccessibleAbstractSlider::text(t);
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 380, as _ZNK25QAccessibleAbstractSlider12currentValueEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QVariant QAccessibleAbstractSlider::currentValue() const
{
    return abstractSlider()->value();
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 390, as _ZNK25QAccessibleAbstractSlider12maximumValueEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QVariant QAccessibleAbstractSlider::maximumValue() const
{
    return abstractSlider()->maximum();
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 395, as _ZNK25QAccessibleAbstractSlider12minimumValueEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QVariant QAccessibleAbstractSlider::minimumValue() const
{
    return abstractSlider()->minimum();
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 364, as _ZNK25QAccessibleAbstractSlider13attributeKeysEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QList<QAccessible::Attribute> QAccessibleAbstractSlider::attributeKeys() const
{
    QList<QAccessible::Attribute> keys = QAccessibleWidgetV2::attributeKeys();
    keys.append(QAccessible::Attribute::Orientation);

    return keys;
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 372, as _ZNK25QAccessibleAbstractSlider14attributeValueEN11QAccessible9AttributeE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QVariant QAccessibleAbstractSlider::attributeValue(QAccessible::Attribute key) const
{
    if (key == QAccessible::Attribute::Orientation)
        return QVariant::fromValue(abstractSlider()->orientation());

    return QAccessibleWidgetV2::attributeValue(key);
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 400, as _ZNK25QAccessibleAbstractSlider15minimumStepSizeEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QVariant QAccessibleAbstractSlider::minimumStepSize() const
{
    return abstractSlider()->singleStep();
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 338, as _ZNK17QAccessibleSlider6sliderEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QSlider *QAccessibleSlider::slider() const
{
    return qobject_cast<QSlider*>(object());
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 405, as _ZNK25QAccessibleAbstractSlider14abstractSliderEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QAbstractSlider *QAccessibleAbstractSlider::abstractSlider() const
{
    return static_cast<QAbstractSlider *>(object());
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/rangecontrols.cpp, line 330, as _ZN17QAccessibleSliderC1EP7QWidget
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
inline QAccessibleSlider::QAccessibleSlider(QWidget *w)
: QAccessibleAbstractSlider(w)
{
    Q_ASSERT(slider());
    addControllingSignal("valueChanged(int)"_L1);
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleSlider that Python can take functions over in. Every QAccessibleSlider
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef QString * (*CuteQAccessibleSliderCall0)(const void *, int, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef void * (*CuteQAccessibleSliderCall1)(const void *, int, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleSliderCall2)(const void *, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef const QVariant * (*CuteQAccessibleSliderCall3)(const void *, int, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef const QVariant * (*CuteQAccessibleSliderCall4)(const void *, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef void (*CuteQAccessibleSliderCall5)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef const QVariant * (*CuteQAccessibleSliderCall6)(const void *, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef const QVariant * (*CuteQAccessibleSliderCall7)(const void *, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
typedef const QVariant * (*CuteQAccessibleSliderCall8)(const void *, int *);
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleSliderCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleSliderCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleSliderCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleSliderCall12)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleSliderCall13)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleSliderCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleSliderCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleSliderCall16)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleSliderCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QAccessible::State * (*CuteQAccessibleSliderCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleSliderCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleSliderCall20)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleSliderCall21)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleSliderCall22)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleSliderCall23)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleSliderCall24)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleSliderCall25)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleSliderCall26)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleSliderCall27)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleSliderCall28)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleSliderCall29)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleSlider : public QAccessibleSlider {
public:
  using QAccessibleSlider::QAccessibleSlider;
  void *taken[30] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12currentValueEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZN25QAccessibleValueInterface15setCurrentValueERK8QVariant")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12maximumValueEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12minimumValueEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface15minimumStepSizeEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  QString QAccessibleSlider::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall0 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleSlider::text(t);
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  void
  //      *QAccessibleAbstractSlider::interface_cast(QAccessible::Interface
  //      Type t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall1 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleAbstractSlider::interface_cast(t);
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  QList<QAccessible::Attribute>
  //      QAccessibleAbstractSlider::attributeKeys() const
  QList<QAccessible::Attribute> attributeKeys() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall2 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall2>(taken[2]);
      const QList<QAccessible::Attribute> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleAbstractSlider::attributeKeys();
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  QVariant
  //      QAccessibleAbstractSlider::attributeValue(QAccessible::Attribute
  //      key) const
  QVariant attributeValue(QAccessible::Attribute key) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall3 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleAbstractSlider::attributeValue(key);
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  QVariant QAccessibleAbstractSlider::currentValue() const
  QVariant currentValue() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall4 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall4>(taken[4]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleAbstractSlider::currentValue();
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  void QAccessibleAbstractSlider::setCurrentValue(const QVariant
  //      &value)
  void setCurrentValue(const QVariant &value) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall5 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall5>(taken[5]);
      cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleAbstractSlider::setCurrentValue(value);
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  QVariant QAccessibleAbstractSlider::maximumValue() const
  QVariant maximumValue() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall6 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall6>(taken[6]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleAbstractSlider::maximumValue();
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  QVariant QAccessibleAbstractSlider::minimumValue() const
  QVariant minimumValue() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall7 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall7>(taken[7]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleAbstractSlider::minimumValue();
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
  //  QVariant QAccessibleAbstractSlider::minimumStepSize() const
  QVariant minimumStepSize() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall8 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall8>(taken[8]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleAbstractSlider::minimumStepSize();
  }
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall9 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall10 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::childCount() const
  int childCount() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall11 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall11>(taken[11]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::childCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall12 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall12>(taken[12]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::indexOfChild(child);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall13 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleWidget::rect() const
  QRect rect() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall14 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall14>(taken[14]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall15 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall16 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::child(index);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleWidget::role() const
  QAccessible::Role role() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall17 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleWidget::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::State QAccessibleWidget::state() const
  QAccessible::State state() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall18 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall18>(taken[18]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::state();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall19 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall19>(taken[19]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall20 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall20>(taken[20]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::actionNames() const
  QStringList actionNames() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall21 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall21>(taken[21]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleWidget::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall22 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall22>(taken[22]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleWidget::doAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall23 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall23>(taken[23]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall24 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall24>(taken[24]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleObject::setText(QAccessible::Text t, const QString
  //      &text)
  void setText(QAccessible::Text t, const QString &text) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall25 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall25>(taken[25]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleObject::setText(t, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall26 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall26>(taken[26]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleObject::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall27 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall28 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAccessibleSliderCall29 cuteCall = reinterpret_cast<CuteQAccessibleSliderCall29>(taken[29]);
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

//  QString QAccessibleSlider::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QAccessibleSlider4textEN11QAccessible4TextE(
    const QAccessibleSlider *self,
    QAccessible::Text t) {
  return new QString(self->text(t));
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
//  QSlider *QAccessibleSlider::slider() const
extern "C" Q_DECL_EXPORT
QSlider *ritual_ZNK17QAccessibleSlider6sliderEv(
    const QAccessibleSlider *self) {
  return self->slider();
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

//  a Python function taken by a CuteQAccessibleSlider, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleSlider(
    QAccessibleSlider *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleSlider *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
//  QString QAccessibleSlider::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK17QAccessibleSlider4textEN11QAccessible4TextE(
    const QAccessibleSlider *self,
    QAccessible::Text t) {
  return new QString(self->QAccessibleSlider::text(t));
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)
//  QAccessibleSlider::QAccessibleSlider(QWidget *w)
extern "C" Q_DECL_EXPORT
QAccessibleSlider *ritual_ZN17QAccessibleSliderC1EP7QWidget(QWidget *w) {
  return new CuteQAccessibleSlider(w);
}
#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(slider)

//  the QMetaType of QAccessibleSlider, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleSlider() {
  return new QMetaType(QMetaType::fromType<QAccessibleSlider>());
}

#endif  // QT_CONFIG(slider)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
