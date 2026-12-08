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

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 934, as _ZN18qdesigner_internal14ToolBoxCommandD2Ev
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline ToolBoxCommand::~ToolBoxCommand() = default;
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 928, as _ZN18qdesigner_internal14ToolBoxCommandC1EP28QDesignerFormWindowInterface
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline ToolBoxCommand::ToolBoxCommand(QDesignerFormWindowInterface *formWindow)  :
    QDesignerFormWindowCommand(QString(), formWindow),
    m_index(-1)
{
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 936, as _ZN18qdesigner_internal14ToolBoxCommand4initEP8QToolBox
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void ToolBoxCommand::init(QToolBox *toolBox)
{
    m_toolBox = toolBox;
    m_index = m_toolBox->currentIndex();
    m_widget = m_toolBox->widget(m_index);
    m_itemText = m_toolBox->itemText(m_index);
    m_itemIcon = m_toolBox->itemIcon(m_index);
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 945, as _ZN18qdesigner_internal14ToolBoxCommand10removePageEv
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void ToolBoxCommand::removePage()
{
    m_toolBox->removeItem(m_index);

    m_widget->hide();
    m_widget->setParent(formWindow());
    formWindow()->clearSelection();
    formWindow()->selectWidget(m_toolBox, true);

}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 956, as _ZN18qdesigner_internal14ToolBoxCommand7addPageEv
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void ToolBoxCommand::addPage()
{
    m_widget->setParent(m_toolBox);
    m_toolBox->insertItem(m_index, m_widget, m_itemIcon, m_itemText);
    m_toolBox->setCurrentIndex(m_index);

    QDesignerPropertySheetExtension *sheet = qt_extension<QDesignerPropertySheetExtension*>(formWindow()->core()->extensionManager(), m_toolBox);
    if (sheet) {
        qdesigner_internal::PropertySheetStringValue itemText(m_itemText);
        sheet->setProperty(sheet->indexOf(u"currentItemText"_s), QVariant::fromValue(itemText));
    }

    m_widget->show();
    formWindow()->clearSelection();
    formWindow()->selectWidget(m_toolBox, true);
}
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  A qdesigner_internal::ToolBoxCommand that Python can take functions over in. Every qdesigner_internal::ToolBoxCommand
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_ToolBoxCommandCall0)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef void (*Cuteqdesigner_internal_ToolBoxCommandCall1)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef int (*Cuteqdesigner_internal_ToolBoxCommandCall2)(const void *, int *);
#endif  // QT_CONFIG(undocommand)
#if QT_CONFIG(undocommand)
typedef bool (*Cuteqdesigner_internal_ToolBoxCommandCall3)(const void *, const QUndoCommand *, int *);
#endif  // QT_CONFIG(undocommand)
class Cuteqdesigner_internal_ToolBoxCommand : public qdesigner_internal::ToolBoxCommand {
public:
  using qdesigner_internal::ToolBoxCommand::ToolBoxCommand;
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
      Cuteqdesigner_internal_ToolBoxCommandCall0 call = reinterpret_cast<Cuteqdesigner_internal_ToolBoxCommandCall0>(taken[0]);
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
      Cuteqdesigner_internal_ToolBoxCommandCall1 call = reinterpret_cast<Cuteqdesigner_internal_ToolBoxCommandCall1>(taken[1]);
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
      Cuteqdesigner_internal_ToolBoxCommandCall2 call = reinterpret_cast<Cuteqdesigner_internal_ToolBoxCommandCall2>(taken[2]);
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
      Cuteqdesigner_internal_ToolBoxCommandCall3 call = reinterpret_cast<Cuteqdesigner_internal_ToolBoxCommandCall3>(taken[3]);
      bool given = call(this, other, &handled);
      if (handled) return given;
    }
    return QUndoCommand::mergeWith(other);
  }
#endif  // QT_CONFIG(undocommand)
};

//  qdesigner_internal::ToolBoxCommand::ToolBoxCommand(QDesignerFormWindowInt
//      erface *formWindow)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ToolBoxCommand *ritual_ZN18qdesigner_internal14ToolBoxCommandC1EP28QDesignerFormWindowInterface(
    QDesignerFormWindowInterface *formWindow) {
  return new Cuteqdesigner_internal_ToolBoxCommand(formWindow);
}

//  qdesigner_internal::ToolBoxCommand::~ToolBoxCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ToolBoxCommandD1Ev(
    qdesigner_internal::ToolBoxCommand *self) {
  delete self;
}

//  void qdesigner_internal::ToolBoxCommand::init(QToolBox *toolBox)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ToolBoxCommand4initEP8QToolBox(
    qdesigner_internal::ToolBoxCommand *self,
    QToolBox *toolBox) {
  self->init(toolBox);
}

//  void qdesigner_internal::ToolBoxCommand::removePage()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ToolBoxCommand10removePageEv(
    qdesigner_internal::ToolBoxCommand *self) {
  self->removePage();
}

//  void qdesigner_internal::ToolBoxCommand::addPage()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14ToolBoxCommand7addPageEv(
    qdesigner_internal::ToolBoxCommand *self) {
  self->addPage();
}

//  a Python function taken by a Cuteqdesigner_internal_ToolBoxCommand, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_ToolBoxCommand(
    qdesigner_internal::ToolBoxCommand *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_ToolBoxCommand *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qicon.h>

//  reads the data member int qdesigner_internal::ToolBoxCommand::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal14ToolBoxCommand7m_index(
    qdesigner_internal::ToolBoxCommand *self) {
  return self->m_index;
}

//  writes the data member int qdesigner_internal::ToolBoxCommand::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ToolBoxCommand7m_index(
    qdesigner_internal::ToolBoxCommand *self,
    int value) {
  self->m_index = value;
}

//  reads the data member QString
//      qdesigner_internal::ToolBoxCommand::m_itemText
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal14ToolBoxCommand10m_itemText(
    qdesigner_internal::ToolBoxCommand *self) {
  return new QString(self->m_itemText);
}

//  writes the data member QString
//      qdesigner_internal::ToolBoxCommand::m_itemText
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ToolBoxCommand10m_itemText(
    qdesigner_internal::ToolBoxCommand *self,
    const QString *value) {
  self->m_itemText = *value;
}

//  reads the data member QIcon
//      qdesigner_internal::ToolBoxCommand::m_itemIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_18qdesigner_internal14ToolBoxCommand10m_itemIcon(
    qdesigner_internal::ToolBoxCommand *self) {
  return &self->m_itemIcon;
}

//  writes the data member QIcon
//      qdesigner_internal::ToolBoxCommand::m_itemIcon
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ToolBoxCommand10m_itemIcon(
    qdesigner_internal::ToolBoxCommand *self,
    const QIcon *value) {
  self->m_itemIcon = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QToolBox>
//      qdesigner_internal::ToolBoxCommand::m_toolBox
extern "C" Q_DECL_EXPORT
QToolBox *ritual_get_18qdesigner_internal14ToolBoxCommand9m_toolBox(
    qdesigner_internal::ToolBoxCommand *self) {
  return (self->m_toolBox).data();
}

//  writes the data member QPointer<QToolBox>
//      qdesigner_internal::ToolBoxCommand::m_toolBox
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ToolBoxCommand9m_toolBox(
    qdesigner_internal::ToolBoxCommand *self,
    QToolBox *value) {
  self->m_toolBox = QPointer<QToolBox>(value);
}

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::ToolBoxCommand::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal14ToolBoxCommand8m_widget(
    qdesigner_internal::ToolBoxCommand *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::ToolBoxCommand::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14ToolBoxCommand8m_widget(
    qdesigner_internal::ToolBoxCommand *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ToolBoxCommand, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ToolBoxCommand() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ToolBoxCommand>());
}
