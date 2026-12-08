//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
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

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 1084, as _ZN18qdesigner_internal16TabWidgetCommandD2Ev
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline TabWidgetCommand::~TabWidgetCommand() = default;
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 1078, as _ZN18qdesigner_internal16TabWidgetCommandC1EP28QDesignerFormWindowInterface
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline TabWidgetCommand::TabWidgetCommand(QDesignerFormWindowInterface *formWindow) :
    QDesignerFormWindowCommand(QString(), formWindow),
    m_index(-1)
{
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 1086, as _ZN18qdesigner_internal16TabWidgetCommand4initEP10QTabWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void TabWidgetCommand::init(QTabWidget *tabWidget)
{
    m_tabWidget = tabWidget;
    m_index = m_tabWidget->currentIndex();
    m_widget = m_tabWidget->widget(m_index);
    m_itemText = m_tabWidget->tabText(m_index);
    m_itemIcon = m_tabWidget->tabIcon(m_index);
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 1095, as _ZN18qdesigner_internal16TabWidgetCommand10removePageEv
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void TabWidgetCommand::removePage()
{
    m_tabWidget->removeTab(m_index);

    m_widget->hide();
    m_widget->setParent(formWindow());
    m_tabWidget->setCurrentIndex(qMin(m_index, m_tabWidget->count()));

    formWindow()->clearSelection();
    formWindow()->selectWidget(m_tabWidget, true);
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 1107, as _ZN18qdesigner_internal16TabWidgetCommand7addPageEv
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void TabWidgetCommand::addPage()
{
    m_widget->setParent(nullptr);
    m_tabWidget->insertTab(m_index, m_widget, m_itemIcon, m_itemText);
    m_widget->show();
    m_tabWidget->setCurrentIndex(m_index);

    QDesignerPropertySheetExtension *sheet = qt_extension<QDesignerPropertySheetExtension*>(formWindow()->core()->extensionManager(), m_tabWidget);
    if (sheet) {
        qdesigner_internal::PropertySheetStringValue itemText(m_itemText);
        sheet->setProperty(sheet->indexOf(u"currentTabText"_s),
                           QVariant::fromValue(itemText));
    }

    formWindow()->clearSelection();
    formWindow()->selectWidget(m_tabWidget, true);
}
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  A qdesigner_internal::TabWidgetCommand that Python can take functions over in. Every qdesigner_internal::TabWidgetCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_TabWidgetCommandCall0)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_TabWidgetCommandCall1)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_TabWidgetCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_TabWidgetCommandCall3)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_TabWidgetCommand : public qdesigner_internal::TabWidgetCommand {
public:
  using qdesigner_internal::TabWidgetCommand::TabWidgetCommand;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand4undoEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand4redoEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZNK12QUndoCommand2idEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
    if (!std::strcmp(key, "_ZN12QUndoCommand9mergeWithEPKS_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(undocommand)
    return false;
  }

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::QDesignerFormWindowCommand::undo()
  void undo() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_TabWidgetCommandCall0 call = reinterpret_cast<Cuteqdesigner_internal_TabWidgetCommandCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::QDesignerFormWindowCommand::undo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  void qdesigner_internal::QDesignerFormWindowCommand::redo()
  void redo() override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_TabWidgetCommandCall1 call = reinterpret_cast<Cuteqdesigner_internal_TabWidgetCommandCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::QDesignerFormWindowCommand::redo();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  int QUndoCommand::id() const
  int id() const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_TabWidgetCommandCall2 call = reinterpret_cast<Cuteqdesigner_internal_TabWidgetCommandCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QUndoCommand::id();
  }
#endif  // QT_CONFIG(undocommand)

#if QT_CONFIG(undocommand)
  //  bool QUndoCommand::mergeWith(const QUndoCommand *other)
  bool mergeWith(const QUndoCommand *other) override {
    if (taken[3]) {
      int handled = 0;
      Cuteqdesigner_internal_TabWidgetCommandCall3 call = reinterpret_cast<Cuteqdesigner_internal_TabWidgetCommandCall3>(taken[3]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::TabWidgetCommand::TabWidgetCommand(QDesignerFormWindo
//      wInterface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::TabWidgetCommand *ritual_ZN18qdesigner_internal16TabWidgetCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_TabWidgetCommand(formWindow);
}

//  qdesigner_internal::TabWidgetCommand::~TabWidgetCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16TabWidgetCommandD1Ev(
    qdesigner_internal::TabWidgetCommand *self) {
  delete self;
}

//  void qdesigner_internal::TabWidgetCommand::init(QTabWidget *tabWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16TabWidgetCommand4initEP10QTabWidget(
    qdesigner_internal::TabWidgetCommand *self,
    QTabWidget *tabWidget) {
  self->init(tabWidget);
}

//  void qdesigner_internal::TabWidgetCommand::removePage()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16TabWidgetCommand10removePageEv(
    qdesigner_internal::TabWidgetCommand *self) {
  self->removePage();
}

//  void qdesigner_internal::TabWidgetCommand::addPage()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16TabWidgetCommand7addPageEv(
    qdesigner_internal::TabWidgetCommand *self) {
  self->addPage();
}

//  a Python function taken by a Cuteqdesigner_internal_TabWidgetCommand, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_TabWidgetCommand(
    qdesigner_internal::TabWidgetCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_TabWidgetCommand *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qicon.h>

//  reads the data member int qdesigner_internal::TabWidgetCommand::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal16TabWidgetCommand7m_index(
    qdesigner_internal::TabWidgetCommand *self) {
  return self->m_index;
}

//  writes the data member int qdesigner_internal::TabWidgetCommand::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16TabWidgetCommand7m_index(
    qdesigner_internal::TabWidgetCommand *self,
    int value) {
  self->m_index = value;
}

//  reads the data member QString
//      qdesigner_internal::TabWidgetCommand::m_itemText
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal16TabWidgetCommand10m_itemText(
    qdesigner_internal::TabWidgetCommand *self) {
  return new QString(self->m_itemText);
}

//  writes the data member QString
//      qdesigner_internal::TabWidgetCommand::m_itemText
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16TabWidgetCommand10m_itemText(
    qdesigner_internal::TabWidgetCommand *self,
    const QString *value) {
  self->m_itemText = *value;
}

//  reads the data member QIcon
//      qdesigner_internal::TabWidgetCommand::m_itemIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_18qdesigner_internal16TabWidgetCommand10m_itemIcon(
    qdesigner_internal::TabWidgetCommand *self) {
  return &self->m_itemIcon;
}

//  writes the data member QIcon
//      qdesigner_internal::TabWidgetCommand::m_itemIcon
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16TabWidgetCommand10m_itemIcon(
    qdesigner_internal::TabWidgetCommand *self,
    const QIcon *value) {
  self->m_itemIcon = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QTabWidget>
//      qdesigner_internal::TabWidgetCommand::m_tabWidget
extern "C" Q_DECL_EXPORT
QTabWidget *ritual_get_18qdesigner_internal16TabWidgetCommand11m_tabWidget(
    qdesigner_internal::TabWidgetCommand *self) {
  return (self->m_tabWidget).data();
}

//  writes the data member QPointer<QTabWidget>
//      qdesigner_internal::TabWidgetCommand::m_tabWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16TabWidgetCommand11m_tabWidget(
    qdesigner_internal::TabWidgetCommand *self,
    QTabWidget *value) {
  self->m_tabWidget = QPointer<QTabWidget>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::TabWidgetCommand::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal16TabWidgetCommand8m_widget(
    qdesigner_internal::TabWidgetCommand *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::TabWidgetCommand::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16TabWidgetCommand8m_widget(
    qdesigner_internal::TabWidgetCommand *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::TabWidgetCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_TabWidgetCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::TabWidgetCommand>());
}
