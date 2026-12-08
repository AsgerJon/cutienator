//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/simplewidgets_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/simplewidgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtGui/qaccessible.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/simplewidgets_p.h>
#if QT_CONFIG(abstractbutton)
#include <QtWidgets/qabstractbutton.h>
#endif
#if QT_CONFIG(checkbox)
#include <QtWidgets/qcheckbox.h>
#endif
#if QT_CONFIG(pushbutton)
#include <QtWidgets/qpushbutton.h>
#endif
#if QT_CONFIG(progressbar)
#include <QtWidgets/qprogressbar.h>
#endif
#if QT_CONFIG(statusbar)
#include <QtWidgets/qstatusbar.h>
#endif
#if QT_CONFIG(radiobutton)
#include <QtWidgets/qradiobutton.h>
#endif
#if QT_CONFIG(toolbutton)
#include <QtWidgets/qtoolbutton.h>
#endif
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#endif
#if QT_CONFIG(label)
#include <QtWidgets/qlabel.h>
#endif
#if QT_CONFIG(groupbox)
#include <QtWidgets/qgroupbox.h>
#endif
#if QT_CONFIG(lcdnumber)
#include <QtWidgets/qlcdnumber.h>
#endif
#if QT_CONFIG(lineedit)
#include <QtWidgets/qlineedit.h>
#include <QtWidgets/private/qlineedit_p.h>
#endif
#ifndef QT_NO_PICTURE
#include <QtGui/qpicture.h>
#endif
#if QT_CONFIG(messagebox)
#include <QtWidgets/qmessagebox.h>
#endif
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qwindow.h>
#include <QtWidgets/private/qwindowcontainer_p.h>
#include <QtCore/qvarlengtharray.h>
#if QT_CONFIG(accessibility)
#include <QtGui/private/qaccessiblehelper_p.h>
#endif
#include <QtGui/qvalidator.h>
#ifdef Q_OS_MACOS
#include <QtWidgets/qfocusframe.h>
#endif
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

//  from src/widgets/accessible/simplewidgets.cpp, line 407, as _ZN18QAccessibleDisplayC2EP7QWidgetN11QAccessible4RoleE
#if QT_CONFIG(accessibility)
inline QAccessibleDisplay::QAccessibleDisplay(QWidget *w, QAccessible::Role role)
: QAccessibleWidgetV2(w, role)
{
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 884, as _ZN22QAccessibleProgressBar14interface_castEN11QAccessible13InterfaceTypeE
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
inline void *QAccessibleProgressBar::interface_cast(QAccessible::InterfaceType t)
{
    if (t == QAccessible::ValueInterface)
        return static_cast<QAccessibleValueInterface*>(this);
    return QAccessibleDisplay::interface_cast(t);
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 550, as _ZNK18QAccessibleDisplay13imagePositionEv
#if QT_CONFIG(accessibility)
inline QPoint QAccessibleDisplay::imagePosition() const
{
#if QT_CONFIG(label)
    QLabel *label = qobject_cast<QLabel *>(widget());
    if (!label)
#endif
        return QPoint();
#if QT_CONFIG(label)
    if (label->pixmap().isNull())
        return QPoint();

    return QPoint(label->mapToGlobal(label->pos()));
#endif
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 527, as _ZNK18QAccessibleDisplay16imageDescriptionEv
#if QT_CONFIG(accessibility)
inline QString QAccessibleDisplay::imageDescription() const
{
#if QT_CONFIG(tooltip)
    return widget()->toolTip();
#else
    return QString();
#endif
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 412, as _ZNK18QAccessibleDisplay4roleEv
#if QT_CONFIG(accessibility)
inline QAccessible::Role QAccessibleDisplay::role() const
{
#if QT_CONFIG(label)
    QLabel *l = qobject_cast<QLabel*>(object());
    if (l) {
        if (!l->pixmap().isNull())
            return QAccessible::Graphic;
#ifndef QT_NO_PICTURE
        if (!l->picture().isNull())
            return QAccessible::Graphic;
#endif
#if QT_CONFIG(movie)
        if (l->movie())
            return QAccessible::Animation;
#endif
#if QT_CONFIG(progressbar)
    } else if (qobject_cast<QProgressBar*>(object())) {
        return QAccessible::ProgressBar;
#endif
#if QT_CONFIG(statusbar)
    } else if (qobject_cast<QStatusBar*>(object())) {
        return QAccessible::StatusBar;
#endif
    }
#endif
    return QAccessibleWidgetV2::role();
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 447, as _ZNK18QAccessibleDisplay4textEN11QAccessible4TextE
#if QT_CONFIG(accessibility)
inline QString QAccessibleDisplay::text(QAccessible::Text t) const
{
    QString str;
    switch (t) {
    case QAccessible::Name:
        str = widget()->accessibleName();
        if (str.isEmpty()) {
            if (false) {
#if QT_CONFIG(label)
            } else if (qobject_cast<QLabel*>(object())) {
                QLabel *label = qobject_cast<QLabel*>(object());
                str = label->text();
#ifndef QT_NO_TEXTHTMLPARSER
                if (label->textFormat() == Qt::RichText
                    || (label->textFormat() == Qt::AutoText && Qt::mightBeRichText(str))) {
                    QTextDocument doc;
                    doc.setHtml(str);
                    str = doc.toPlainText();
                }
#endif
#ifndef QT_NO_SHORTCUT
                if (label->buddy())
                    str = qt_accStripAmp(str);
#endif
#endif // QT_CONFIG(label)
#if QT_CONFIG(lcdnumber)
            } else if (qobject_cast<QLCDNumber*>(object())) {
                QLCDNumber *l = qobject_cast<QLCDNumber*>(object());
                if (l->digitCount())
                    str = QString::number(l->value());
                else
                    str = QString::number(l->intValue());
#endif
#if QT_CONFIG(statusbar)
            } else if (qobject_cast<QStatusBar*>(object())) {
                return qobject_cast<QStatusBar*>(object())->currentMessage();
#endif
            }
        }
        break;
    case QAccessible::Value:
#if QT_CONFIG(progressbar)
        if (qobject_cast<QProgressBar*>(object()))
            str = QString::number(qobject_cast<QProgressBar*>(object())->value());
#endif
        break;
    default:
        break;
    }
    if (str.isEmpty())
        str = QAccessibleWidgetV2::text(t);
    return str;
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 440, as _ZNK18QAccessibleDisplay5stateEv
#if QT_CONFIG(accessibility)
inline QAccessible::State QAccessibleDisplay::state() const
{
    QAccessible::State s = QAccessibleWidgetV2::state();
    s.readOnly = true;
    return s;
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 537, as _ZNK18QAccessibleDisplay9imageSizeEv
#if QT_CONFIG(accessibility)
inline QSize QAccessibleDisplay::imageSize() const
{
#if QT_CONFIG(label)
    QLabel *label = qobject_cast<QLabel *>(widget());
    if (!label)
#endif
        return QSize();
#if QT_CONFIG(label)
    return label->pixmap().size();
#endif
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 502, as _ZNK18QAccessibleDisplay9relationsE6QFlagsIN11QAccessible12RelationFlagEE
#if QT_CONFIG(accessibility)
inline QList<std::pair<QAccessibleInterface *, QAccessible::Relation>>
QAccessibleDisplay::relations(QAccessible::Relation match /* = QAccessible::AllRelations */) const
{
    QList<std::pair<QAccessibleInterface *, QAccessible::Relation>> rels =
            QAccessibleWidgetV2::relations(match);
#    if QT_CONFIG(shortcut) && QT_CONFIG(label)
    if (match & QAccessible::Labelled) {
        if (QLabel *label = qobject_cast<QLabel*>(object())) {
            const QAccessible::Relation rel = QAccessible::Labelled;
            if (QAccessibleInterface *iface = QAccessible::queryAccessibleInterface(label->buddy()))
                rels.emplace_back(iface, rel);
        }
    }
#endif
    return rels;
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 891, as _ZNK22QAccessibleProgressBar12currentValueEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
inline QVariant QAccessibleProgressBar::currentValue() const
{
    return progressBar()->value();
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 896, as _ZNK22QAccessibleProgressBar12maximumValueEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
inline QVariant QAccessibleProgressBar::maximumValue() const
{
    return progressBar()->maximum();
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 901, as _ZNK22QAccessibleProgressBar12minimumValueEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
inline QVariant QAccessibleProgressBar::minimumValue() const
{
    return progressBar()->minimum();
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 906, as _ZNK22QAccessibleProgressBar15minimumStepSizeEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
inline QVariant QAccessibleProgressBar::minimumStepSize() const
{
    // This is arbitrary since any value between min and max is valid.
    // Some screen readers (orca use it to calculate how many digits to display though,
    // so it makes sense to return a "sensible" value. Providing 100 increments seems ok.
    return (progressBar()->maximum() - progressBar()->minimum()) / 100.0;
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 519, as _ZN18QAccessibleDisplay14interface_castEN11QAccessible13InterfaceTypeE
#if QT_CONFIG(accessibility)
inline void *QAccessibleDisplay::interface_cast(QAccessible::InterfaceType t)
{
    if (t == QAccessible::ImageInterface)
        return static_cast<QAccessibleImageInterface*>(this);
    return QAccessibleWidgetV2::interface_cast(t);
}
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 878, as _ZN22QAccessibleProgressBarC1EP7QWidget
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
inline QAccessibleProgressBar::QAccessibleProgressBar(QWidget *o)
    : QAccessibleDisplay(o)
{
    Q_ASSERT(progressBar());
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/simplewidgets.cpp, line 914, as _ZNK22QAccessibleProgressBar11progressBarEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
inline QProgressBar *QAccessibleProgressBar::progressBar() const
{
    return qobject_cast<QProgressBar *>(object());
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleProgressBar that Python can take functions over in. Every QAccessibleProgressBar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
typedef void * (*CuteQAccessibleProgressBarCall0)(const void *, int, int *);
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
typedef const QVariant * (*CuteQAccessibleProgressBarCall1)(const void *, int *);
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
typedef const QVariant * (*CuteQAccessibleProgressBarCall2)(const void *, int *);
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
typedef const QVariant * (*CuteQAccessibleProgressBarCall3)(const void *, int *);
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
typedef const QVariant * (*CuteQAccessibleProgressBarCall4)(const void *, int *);
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
typedef void (*CuteQAccessibleProgressBarCall5)(const void *, const QVariant *, int *);
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleProgressBarCall6)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleProgressBarCall7)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QAccessible::State * (*CuteQAccessibleProgressBarCall8)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleProgressBarCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QSize * (*CuteQAccessibleProgressBarCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QPoint * (*CuteQAccessibleProgressBarCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleProgressBarCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleProgressBarCall13)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleProgressBarCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleProgressBarCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleProgressBarCall16)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleProgressBarCall17)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleProgressBarCall18)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleProgressBarCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleProgressBarCall20)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleProgressBarCall21)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleProgressBarCall22)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleProgressBarCall23)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleProgressBarCall24)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleProgressBarCall25)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleProgressBarCall26)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleProgressBarCall27)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleProgressBarCall28)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleProgressBarCall29)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleProgressBarCall30)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleProgressBarCall31)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleProgressBarCall32)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleProgressBar : public QAccessibleProgressBar {
public:
  using QAccessibleProgressBar::QAccessibleProgressBar;
  void *taken[33] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12currentValueEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12maximumValueEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface12minimumValueEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
    if (!std::strcmp(key, "_ZNK25QAccessibleValueInterface15minimumStepSizeEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
    if (!std::strcmp(key, "_ZN25QAccessibleValueInterface15setCurrentValueERK8QVariant")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleImageInterface16imageDescriptionEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleImageInterface9imageSizeEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleImageInterface13imagePositionEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
  //  void
  //      *QAccessibleProgressBar::interface_cast(QAccessible::InterfaceTyp
  //      e t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall0 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleProgressBar::interface_cast(t);
  }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
  //  QVariant QAccessibleProgressBar::currentValue() const
  QVariant currentValue() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall1 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall1>(taken[1]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleProgressBar::currentValue();
  }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
  //  QVariant QAccessibleProgressBar::maximumValue() const
  QVariant maximumValue() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall2 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleProgressBar::maximumValue();
  }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
  //  QVariant QAccessibleProgressBar::minimumValue() const
  QVariant minimumValue() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall3 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleProgressBar::minimumValue();
  }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
  //  QVariant QAccessibleProgressBar::minimumStepSize() const
  QVariant minimumStepSize() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall4 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall4>(taken[4]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleProgressBar::minimumStepSize();
  }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
  //  void QAccessibleProgressBar::setCurrentValue(const QVariant &a0)
  void setCurrentValue(const QVariant &a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall5 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall5>(taken[5]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleProgressBar::setCurrentValue(a0);
  }
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleDisplay::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall6 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall6>(taken[6]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleDisplay::text(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleDisplay::role() const
  QAccessible::Role role() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall7 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleDisplay::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::State QAccessibleDisplay::state() const
  QAccessible::State state() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall8 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall8>(taken[8]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleDisplay::state();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleDisplay::imageDescription() const
  QString imageDescription() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall9 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall9>(taken[9]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleDisplay::imageDescription();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QSize QAccessibleDisplay::imageSize() const
  QSize imageSize() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall10 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall10>(taken[10]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleDisplay::imageSize();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QPoint QAccessibleDisplay::imagePosition() const
  QPoint imagePosition() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall11 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall11>(taken[11]);
      const QPoint * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleDisplay::imagePosition();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessible::Attribute> QAccessibleWidgetV2::attributeKeys()
  //      const
  QList<QAccessible::Attribute> attributeKeys() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall12 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall12>(taken[12]);
      const QList<QAccessible::Attribute> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeKeys();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QVariant QAccessibleWidgetV2::attributeValue(QAccessible::Attribute
  //      key) const
  QVariant attributeValue(QAccessible::Attribute key) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall13 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall13>(taken[13]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall14 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall15 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::childCount() const
  int childCount() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall16 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall17 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall17>(taken[17]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::indexOfChild(child);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall18 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall18>(taken[18]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleWidget::rect() const
  QRect rect() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall19 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall19>(taken[19]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall20 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall20>(taken[20]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall21 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall21>(taken[21]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::child(index);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall22 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall22>(taken[22]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall23 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall23>(taken[23]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::actionNames() const
  QStringList actionNames() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall24 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall24>(taken[24]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleWidget::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall25 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall26 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall26>(taken[26]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall27 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall28 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall28>(taken[28]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleObject::setText(t, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall29 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall29>(taken[29]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleObject::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall30 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall30>(taken[30]);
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
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall31 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQAccessibleProgressBarCall32 cuteCall = reinterpret_cast<CuteQAccessibleProgressBarCall32>(taken[32]);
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

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
//  QAccessibleProgressBar::QAccessibleProgressBar(QWidget *o)
extern "C" Q_DECL_EXPORT
QAccessibleProgressBar *ritual_ZN22QAccessibleProgressBarC1EP7QWidget(
    QWidget *o) {
  return new CuteQAccessibleProgressBar(o);
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  void *QAccessibleProgressBar::interface_cast(QAccessible::InterfaceType
//      t)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QAccessibleProgressBar14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleProgressBar *self,
    QAccessible::InterfaceType t) {
  return self->interface_cast(t);
}

//  QVariant QAccessibleProgressBar::currentValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QAccessibleProgressBar12currentValueEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->currentValue());
}

//  QVariant QAccessibleProgressBar::maximumValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QAccessibleProgressBar12maximumValueEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->maximumValue());
}

//  QVariant QAccessibleProgressBar::minimumValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QAccessibleProgressBar12minimumValueEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->minimumValue());
}

//  QVariant QAccessibleProgressBar::minimumStepSize() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QAccessibleProgressBar15minimumStepSizeEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->minimumStepSize());
}

//  void QAccessibleProgressBar::setCurrentValue(const QVariant &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAccessibleProgressBar15setCurrentValueERK8QVariant(
    QAccessibleProgressBar *self,
    const QVariant *a0) {
  self->setCurrentValue(*a0);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
//  QProgressBar *QAccessibleProgressBar::progressBar() const
extern "C" Q_DECL_EXPORT
QProgressBar *ritual_ZNK22QAccessibleProgressBar11progressBarEv(
    const QAccessibleProgressBar *self) {
  return self->progressBar();
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  QAccessibleProgressBar as the QAccessibleValueInterface it is built on
extern "C" Q_DECL_EXPORT
QAccessibleValueInterface *ritual_cast_QAccessibleProgressBar_QAccessibleValueInterface(
    QAccessibleProgressBar *self) {
  return static_cast<QAccessibleValueInterface *>(self);
}

//  a Python function taken by a CuteQAccessibleProgressBar, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleProgressBar(
    QAccessibleProgressBar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleProgressBar *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
//  void *QAccessibleProgressBar::interface_cast(QAccessible::InterfaceType
//      t)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN22QAccessibleProgressBar14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleProgressBar *self,
    QAccessible::InterfaceType t) {
  return self->QAccessibleProgressBar::interface_cast(t);
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
//  QVariant QAccessibleProgressBar::currentValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK22QAccessibleProgressBar12currentValueEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->QAccessibleProgressBar::currentValue());
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
//  QVariant QAccessibleProgressBar::maximumValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK22QAccessibleProgressBar12maximumValueEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->QAccessibleProgressBar::maximumValue());
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
//  QVariant QAccessibleProgressBar::minimumValue() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK22QAccessibleProgressBar12minimumValueEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->QAccessibleProgressBar::minimumValue());
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)
//  QVariant QAccessibleProgressBar::minimumStepSize() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK22QAccessibleProgressBar15minimumStepSizeEv(
    const QAccessibleProgressBar *self) {
  return new QVariant(self->QAccessibleProgressBar::minimumStepSize());
}
#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)

//  void QAccessibleProgressBar::setCurrentValue(const QVariant &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QAccessibleProgressBar15setCurrentValueERK8QVariant(
    QAccessibleProgressBar *self,
    const QVariant *a0) {
  self->QAccessibleProgressBar::setCurrentValue(*a0);
}

#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(progressbar)

//  the QMetaType of QAccessibleProgressBar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleProgressBar() {
  return new QMetaType(QMetaType::fromType<QAccessibleProgressBar>());
}

#endif  // QT_CONFIG(progressbar)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
