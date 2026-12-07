//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qaccessiblecolorwell_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: added are 4 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblecolorwell_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qaccessible.h>
#include <QtGui/qcolor.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblecolorwell_p.h>
#include <QtCore/qcoreapplication.h>
#if QT_CONFIG(colordialog)
#include <QtWidgets/private/qcolorwell_p.h>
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

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 16, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
class QAccessibleColorWellItem : public QAccessibleInterface
{
    QAccessibleColorWell *m_parent;

    Q_DECLARE_TR_FUNCTIONS(QAccessibleColorWellItem)
public:
    QAccessibleColorWellItem(QAccessibleColorWell *parent);

    virtual bool isValid() const override;
    virtual QObject *object() const override;

    virtual QAccessibleInterface *parent() const override;
    virtual QAccessibleInterface *child(int index) const override;
    virtual QAccessibleInterface *childAt(int x, int y) const override;
    virtual int childCount() const override;
    virtual int indexOfChild(const QAccessibleInterface *) const override;

    virtual QString text(QAccessible::Text t) const override;
    virtual void setText(QAccessible::Text t, const QString &text) override;
    virtual QRect rect() const override;
    virtual QAccessible::Role role() const override;
    virtual QAccessible::State state() const override;
};
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 40, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::QAccessibleColorWellItem
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessibleColorWellItem::QAccessibleColorWellItem(QAccessibleColorWell *parent)
    : m_parent(parent)
{
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 45, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::isValid
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline bool QAccessibleColorWellItem::isValid() const
{
    return m_parent->isValid();
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 50, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::object
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QObject *QAccessibleColorWellItem::object() const
{
    return nullptr;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 55, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::parent
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessibleInterface *QAccessibleColorWellItem::parent() const
{
    return m_parent;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 60, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::child
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessibleInterface *QAccessibleColorWellItem::child(int) const
{
    return nullptr;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 65, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::childAt
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessibleInterface *QAccessibleColorWellItem::childAt(int, int) const
{
    return nullptr;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 70, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::childCount
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline int QAccessibleColorWellItem::childCount() const
{
    return 0;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 75, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::indexOfChild
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline int QAccessibleColorWellItem::indexOfChild(const QAccessibleInterface *) const
{
    return -1;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 80, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::text
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QString QAccessibleColorWellItem::text(QAccessible::Text t) const
{

    if (t == QAccessible::Name) {
        QRgb color = m_parent->colorWell()->rgbValues()[m_parent->indexOfChild(this)];
        //: Color specified via its 3 RGB components (red, green, blue)
        return tr("RGB %1, %2, %3")
                .arg(QString::number(qRed(color)), QString::number(qGreen(color)),
                     QString::number(qBlue(color)));
    }

    return QString();
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 94, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::setText
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline void QAccessibleColorWellItem::setText(QAccessible::Text, const QString &) { }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 96, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::rect
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QRect QAccessibleColorWellItem::rect() const
{
    const QColorWell *well = m_parent->colorWell();
    const int childIndex = m_parent->indexOfChild(this);
    // QColorWell layout is column-based, i.e. color indices 0 to QColorWell::numRows() - 1
    // are in first column, see QColorWell::paintCellContents
    const int col = childIndex / well->numRows();
    const int row = childIndex % well->numRows();

    return m_parent->colorWell()->cellGeometry(row, col).translated(m_parent->rect().topLeft());
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 108, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::role
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessible::Role QAccessibleColorWellItem::role() const
{
    return QAccessible::ListItem;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 113, as local:qaccessiblecolorwell.cpp:QAccessibleColorWellItem::state
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessible::State QAccessibleColorWellItem::state() const
{
    QAccessible::State state;

    state.invisible = m_parent->state().invisible;

    state.focusable = true;
    const int childIndex = m_parent->indexOfChild(this);
    Q_ASSERT(childIndex >= 0);
    QColorWell *well = m_parent->colorWell();
    if (well->hasFocus() && well->index(well->currentRow(), well->currentColumn()) == childIndex)
        state.focused = true;

    state.selectable = true;
    if (well->index(well->selectedRow(), well->selectedColumn() == childIndex))
        state.selected = true;

    return state;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 139, as _ZN20QAccessibleColorWellD2Ev
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessibleColorWell::~QAccessibleColorWell()
{
    for (const std::optional<QAccessible::Id> &childId : m_childIds) {
        if (childId.has_value())
            QAccessible::deleteAccessibleInterface(childId.value());
    }
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 176, as _ZNK20QAccessibleColorWell10childCountEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline int QAccessibleColorWell::childCount() const
{
    const QColorWell *well = colorWell();
    return well->numCols() * well->numRows();
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 163, as _ZNK20QAccessibleColorWell12indexOfChildEPK20QAccessibleInterface
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline int QAccessibleColorWell::indexOfChild(const QAccessibleInterface *child) const
{
    auto it = std::find_if(m_childIds.cbegin(), m_childIds.cend(),
                           [child](const std::optional<QAccessible::Id> &id) {
                               return id.has_value()
                                       && QAccessible::accessibleInterface(id.value()) == child;
                           });
    if (it != m_childIds.cend())
        return std::distance(m_childIds.cbegin(), it);

    return -1;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 147, as _ZNK20QAccessibleColorWell5childEi
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessibleInterface *QAccessibleColorWell::child(int index) const
{
    if (index < 0 || static_cast<size_t>(index) >= m_childIds.size())
        return nullptr;

    std::optional<QAccessible::Id> childId = m_childIds.at(index);
    if (childId.has_value())
        return QAccessible::accessibleInterface(childId.value());

    QAccessibleInterface *child =
            new QAccessibleColorWellItem(const_cast<QAccessibleColorWell *>(this));
    const QAccessible::Id id = QAccessible::registerAccessibleInterface(child);
    m_childIds[index] = id;
    return child;
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 133, as _ZN20QAccessibleColorWellC1EP7QWidget
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QAccessibleColorWell::QAccessibleColorWell(QWidget *widget)
    : QAccessibleWidgetV2(widget, QAccessible::List)
{
    m_childIds.resize(childCount());
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblecolorwell.cpp, line 182, as _ZNK20QAccessibleColorWell9colorWellEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
inline QColorWell *QAccessibleColorWell::colorWell() const
{
    return qobject_cast<QColorWell *>(object());
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

//  A QAccessibleColorWell that Python can take functions over in. Every QAccessibleColorWell
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
typedef void * (*CuteQAccessibleColorWellCall0)(const void *, int, int *);
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
typedef int (*CuteQAccessibleColorWellCall1)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
typedef int (*CuteQAccessibleColorWellCall2)(const void *, int *);
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleColorWellCall3)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessible::Attribute> * (*CuteQAccessibleColorWellCall4)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QVariant * (*CuteQAccessibleColorWellCall5)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleColorWellCall6)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleColorWellCall7)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleColorWellCall8)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleColorWellCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleColorWellCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleColorWellCall11)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleColorWellCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QAccessible::State * (*CuteQAccessibleColorWellCall13)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleColorWellCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleColorWellCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleColorWellCall16)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleColorWellCall17)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleColorWellCall18)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleColorWellCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleColorWellCall20)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleColorWellCall21)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleColorWellCall22)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleColorWellCall23)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleColorWellCall24)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleColorWell : public QAccessibleColorWell {
public:
  using QAccessibleColorWell::QAccessibleColorWell;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface13attributeKeysEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK30QAccessibleAttributesInterface14attributeValueEN11QAccessible9AttributeE")) {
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
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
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
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
  //  QAccessibleInterface *QAccessibleColorWell::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall0 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleColorWell::child(index);
  }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
  //  int QAccessibleColorWell::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall1 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall1>(taken[1]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleColorWell::indexOfChild(child);
  }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
  //  int QAccessibleColorWell::childCount() const
  int childCount() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall2 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleColorWell::childCount();
  }
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void *QAccessibleWidgetV2::interface_cast(QAccessible::InterfaceType
  //      t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall3 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleWidgetV2::interface_cast(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessible::Attribute> QAccessibleWidgetV2::attributeKeys()
  //      const
  QList<QAccessible::Attribute> attributeKeys() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall4 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall4>(taken[4]);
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
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall5 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(key), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidgetV2::attributeValue(key);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall6 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall7 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall8 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleWidget::rect() const
  QRect rect() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall9 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall9>(taken[9]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall10 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleWidget::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall11 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall11>(taken[11]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleWidget::text(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleWidget::role() const
  QAccessible::Role role() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall12 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall12>(taken[12]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleWidget::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::State QAccessibleWidget::state() const
  QAccessible::State state() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall13 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall13>(taken[13]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::state();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall14 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall14>(taken[14]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall15 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall15>(taken[15]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::actionNames() const
  QStringList actionNames() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall16 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall16>(taken[16]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleWidget::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall17 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall18 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall18>(taken[18]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall19 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall20 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall20>(taken[20]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleObject::setText(t, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall21 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall21>(taken[21]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleObject::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall22 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall23 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAccessibleColorWellCall24 cuteCall = reinterpret_cast<CuteQAccessibleColorWellCall24>(taken[24]);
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
#if QT_CONFIG(colordialog)
//  QAccessibleColorWell::QAccessibleColorWell(QWidget *widget)
extern "C" Q_DECL_EXPORT
QAccessibleColorWell *ritual_ZN20QAccessibleColorWellC1EP7QWidget(
    QWidget *widget) {
  return new CuteQAccessibleColorWell(widget);
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  QAccessibleColorWell::~QAccessibleColorWell()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAccessibleColorWellD1Ev(QAccessibleColorWell *self) {
  delete self;
}

//  QAccessibleInterface *QAccessibleColorWell::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK20QAccessibleColorWell5childEi(
    const QAccessibleColorWell *self,
    int index) {
  return self->child(index);
}

//  int QAccessibleColorWell::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QAccessibleColorWell12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleColorWell *self,
    const QAccessibleInterface *child) {
  return self->indexOfChild(child);
}

//  int QAccessibleColorWell::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QAccessibleColorWell10childCountEv(
    const QAccessibleColorWell *self) {
  return self->childCount();
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
//  QColorWell *QAccessibleColorWell::colorWell() const
extern "C" Q_DECL_EXPORT
QColorWell *ritual_ZNK20QAccessibleColorWell9colorWellEv(
    const QAccessibleColorWell *self) {
  return self->colorWell();
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

//  a Python function taken by a CuteQAccessibleColorWell, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleColorWell(
    QAccessibleColorWell *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleColorWell *>(self)->take(key, call);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
//  QAccessibleInterface *QAccessibleColorWell::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK20QAccessibleColorWell5childEi(
    const QAccessibleColorWell *self,
    int index) {
  return self->QAccessibleColorWell::child(index);
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
//  int QAccessibleColorWell::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QAccessibleColorWell12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleColorWell *self,
    const QAccessibleInterface *child) {
  return self->QAccessibleColorWell::indexOfChild(child);
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)
//  int QAccessibleColorWell::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QAccessibleColorWell10childCountEv(
    const QAccessibleColorWell *self) {
  return self->QAccessibleColorWell::childCount();
}
#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(colordialog)

//  the QMetaType of QAccessibleColorWell, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleColorWell() {
  return new QMetaType(QMetaType::fromType<QAccessibleColorWell>());
}

#endif  // QT_CONFIG(colordialog)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
