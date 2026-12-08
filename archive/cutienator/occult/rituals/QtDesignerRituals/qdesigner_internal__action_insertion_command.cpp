//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#include <QtDesigner/private/qdesigner_utils_p.h>
#include <QtDesigner/private/layout_p.h>
#include <QtDesigner/private/qlayout_widget_p.h>
#include <QtDesigner/private/qdesigner_widget_p.h>
#include <QtDesigner/private/qdesigner_menu_p.h>
#include <QtDesigner/private/shared_enums_p.h>
#include <QtDesigner/private/metadatabase_p.h>
#include <QtDesigner/private/formwindowbase_p.h>
#include <QtDesigner/abstractformbuilder.h>
#include <QtDesigner/abstractformwindow.h>
#include <QtDesigner/abstractformeditor.h>
#include <QtDesigner/propertysheet.h>
#include <QtDesigner/abstractactioneditor.h>
#include <QtDesigner/abstractpropertyeditor.h>
#include <QtDesigner/qextensionmanager.h>
#include <QtDesigner/container.h>
#include <QtDesigner/layoutdecoration.h>
#include <QtDesigner/abstractwidgetfactory.h>
#include <QtDesigner/abstractobjectinspector.h>
#include <QtDesigner/abstractintegration.h>
#include <QtDesigner/abstractformwindowcursor.h>
#include <QtCore/qdebug.h>
#include <QtCore/qtextstream.h>
#include <QtCore/qqueue.h>
#include <QtWidgets/qmenubar.h>
#include <QtWidgets/qstatusbar.h>
#include <QtWidgets/qtoolbar.h>
#include <QtWidgets/qtoolbox.h>
#include <QtWidgets/qstackedwidget.h>
#include <QtWidgets/qtabwidget.h>
#include <QtWidgets/qtablewidget.h>
#include <QtWidgets/qtreewidget.h>
#include <QtWidgets/qlistwidget.h>
#include <QtWidgets/qcombobox.h>
#include <QtWidgets/qsplitter.h>
#include <QtWidgets/qdockwidget.h>
#include <QtWidgets/qmainwindow.h>
#include <QtWidgets/qwizard.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qformlayout.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 2660, as _ZN18qdesigner_internal22ActionInsertionCommandC1ERK7QStringP28QDesignerFormWindowInterface
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline ActionInsertionCommand::ActionInsertionCommand(const QString &text, QDesignerFormWindowInterface *formWindow) :
    QDesignerFormWindowCommand(text, formWindow),
    m_parentWidget(nullptr),
    m_action(nullptr),
    m_beforeAction(nullptr),
    m_update(false)
{
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 2669, as _ZN18qdesigner_internal22ActionInsertionCommand4initEP7QWidgetP7QActionS4_b
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void ActionInsertionCommand::init(QWidget *parentWidget, QAction *action, QAction *beforeAction, bool update)
{
    Q_ASSERT(m_parentWidget == nullptr);
    Q_ASSERT(m_action == nullptr);

    m_parentWidget = parentWidget;
    m_action = action;
    m_beforeAction = beforeAction;
    m_update = update;
}
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  qdesigner_internal::ActionInsertionCommand::ActionInsertionCommand(const
//      QString &text, QDesignerFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ActionInsertionCommand *ritual_ZN18qdesigner_internal22ActionInsertionCommandC1ERK7QStringP28QDesignerFormWindowInterface(
    const QString *text,
    QDesignerFormWindowInterface *formWindow) {
  return new qdesigner_internal::ActionInsertionCommand(*text, formWindow);
}

//  void qdesigner_internal::ActionInsertionCommand::init(QWidget
//      *parentWidget, QAction *action, QAction *beforeAction, bool update)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal22ActionInsertionCommand4initEP7QWidgetP7QActionS4_b(
    qdesigner_internal::ActionInsertionCommand *self,
    QWidget *parentWidget,
    QAction *action,
    QAction *beforeAction,
    bool update) {
  self->init(parentWidget, action, beforeAction, update);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWidget *
//      qdesigner_internal::ActionInsertionCommand::m_parentWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal22ActionInsertionCommand14m_parentWidget(
    qdesigner_internal::ActionInsertionCommand *self) {
  return self->m_parentWidget;
}

//  writes the data member QWidget *
//      qdesigner_internal::ActionInsertionCommand::m_parentWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22ActionInsertionCommand14m_parentWidget(
    qdesigner_internal::ActionInsertionCommand *self,
    QWidget *value) {
  self->m_parentWidget = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionInsertionCommand::m_action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal22ActionInsertionCommand8m_action(
    qdesigner_internal::ActionInsertionCommand *self) {
  return self->m_action;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionInsertionCommand::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22ActionInsertionCommand8m_action(
    qdesigner_internal::ActionInsertionCommand *self,
    QAction *value) {
  self->m_action = value;
}

//  reads the data member QAction *
//      qdesigner_internal::ActionInsertionCommand::m_beforeAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal22ActionInsertionCommand14m_beforeAction(
    qdesigner_internal::ActionInsertionCommand *self) {
  return self->m_beforeAction;
}

//  writes the data member QAction *
//      qdesigner_internal::ActionInsertionCommand::m_beforeAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22ActionInsertionCommand14m_beforeAction(
    qdesigner_internal::ActionInsertionCommand *self,
    QAction *value) {
  self->m_beforeAction = value;
}

//  reads the data member bool
//      qdesigner_internal::ActionInsertionCommand::m_update
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal22ActionInsertionCommand8m_update(
    qdesigner_internal::ActionInsertionCommand *self) {
  return self->m_update;
}

//  writes the data member bool
//      qdesigner_internal::ActionInsertionCommand::m_update
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal22ActionInsertionCommand8m_update(
    qdesigner_internal::ActionInsertionCommand *self,
    bool value) {
  self->m_update = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ActionInsertionCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ActionInsertionCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ActionInsertionCommand>());
}
