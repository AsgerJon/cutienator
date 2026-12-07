//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcompiler_p.h>
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#include <QtCore/qxmlstream.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qfile.h>
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#ifndef BUILD_QSCXMLC
#include <QtScxml/private/qscxmlinvokableservice_p.h>
#include <QtScxml/private/qscxmldatamodel_p.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
#include <QtScxml/qscxmlstatemachine.h>
#include <QtScxml/private/qscxmltabledata_p.h>
#include <QtCore/private/qmetaobjectbuilder_p.h>
#endif
#include <QtCore/qmap.h>
#include <functional>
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

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 866, as _ZN21QScxmlCompilerPrivate11ParserState12collectCharsEv
inline bool QScxmlCompilerPrivate::ParserState::collectChars() {
    switch (kind) {
    case Content:
    case Data:
    case Script:
        return true;
    default:
        break;
    }
    return false;
}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 2472, as _ZN21QScxmlCompilerPrivate11ParserStateC1ENS0_4KindE
inline QScxmlCompilerPrivate::ParserState::ParserState(QScxmlCompilerPrivate::ParserState::Kind someKind)
    : kind(someKind)
    , instruction(0)
    , instructionContainer(0)
{}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 878, as _ZNK21QScxmlCompilerPrivate11ParserState10validChildENS0_4KindE
inline bool QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind child) const {
    return validChild(kind, child);
}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 882, as _ZN21QScxmlCompilerPrivate11ParserState10validChildENS0_4KindES1_
inline bool QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind parent, ParserState::Kind child)
{
    switch (parent) {
    case ParserState::Scxml:
        switch (child) {
        case ParserState::State:
        case ParserState::Parallel:
        case ParserState::Final:
        case ParserState::DataModel:
        case ParserState::Script:
        case ParserState::Transition:
            return true;
        default:
            break;
        }
        return false;
    case ParserState::State:
        switch (child) {
        case ParserState::OnEntry:
        case ParserState::OnExit:
        case ParserState::Transition:
        case ParserState::Initial:
        case ParserState::State:
        case ParserState::Parallel:
        case ParserState::Final:
        case ParserState::History:
        case ParserState::DataModel:
        case ParserState::Invoke:
            return true;
        default:
            break;
        }
        return false;
    case ParserState::Parallel:
        switch (child) {
        case ParserState::OnEntry:
        case ParserState::OnExit:
        case ParserState::Transition:
        case ParserState::State:
        case ParserState::Parallel:
        case ParserState::History:
        case ParserState::DataModel:
        case ParserState::Invoke:
            return true;
        default:
            break;
        }
        return false;
    case ParserState::Transition:
        return isExecutableContent(child);
    case ParserState::Initial:
        return (child == ParserState::Transition);
    case ParserState::Final:
        switch (child) {
        case ParserState::OnEntry:
        case ParserState::OnExit:
        case ParserState::DoneData:
            return true;
        default:
            break;
        }
        return false;
    case ParserState::OnEntry:
    case ParserState::OnExit:
        return isExecutableContent(child);
    case ParserState::History:
        return child == ParserState::Transition;
    case ParserState::Raise:
        return false;
    case ParserState::If:
        return child == ParserState::ElseIf || child == ParserState::Else
                || isExecutableContent(child);
    case ParserState::ElseIf:
    case ParserState::Else:
        return false;
    case ParserState::Foreach:
        return isExecutableContent(child);
    case ParserState::Log:
        return false;
    case ParserState::DataModel:
        return (child == ParserState::Data);
    case ParserState::Data:
        return false;
    case ParserState::Assign:
        return false;
    case ParserState::DoneData:
    case ParserState::Send:
        return child == ParserState::Content || child == ParserState::Param;
    case ParserState::Content:
        return child == ParserState::Scxml || isExecutableContent(child);
    case ParserState::Param:
    case ParserState::Cancel:
        return false;
    case ParserState::Finalize:
        return isExecutableContent(child);
    case ParserState::Invoke:
        return child == ParserState::Content || child == ParserState::Finalize
                || child == ParserState::Param;
    case ParserState::Script:
    case ParserState::None:
        break;
    }
    return false;
}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 987, as _ZN21QScxmlCompilerPrivate11ParserState19isExecutableContentENS0_4KindE
inline bool QScxmlCompilerPrivate::ParserState::isExecutableContent(ParserState::Kind kind) {
    switch (kind) {
    case Raise:
    case Send:
    case Log:
    case Script:
    case Assign:
    case If:
    case Foreach:
    case Cancel:
    case Invoke:
        return true;
    default:
        break;
    }
    return false;
}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1005, as _ZN21QScxmlCompilerPrivate11ParserState21nameToParserStateKindE11QStringView
inline QScxmlCompilerPrivate::ParserState::Kind QScxmlCompilerPrivate::ParserState::nameToParserStateKind(QStringView name)
{
    static QMap<QString, ParserState::Kind> nameToKind;
    if (nameToKind.isEmpty()) {
        nameToKind.insert(QLatin1String("scxml"),       Scxml);
        nameToKind.insert(QLatin1String("state"),       State);
        nameToKind.insert(QLatin1String("parallel"),    Parallel);
        nameToKind.insert(QLatin1String("transition"),  Transition);
        nameToKind.insert(QLatin1String("initial"),     Initial);
        nameToKind.insert(QLatin1String("final"),       Final);
        nameToKind.insert(QLatin1String("onentry"),     OnEntry);
        nameToKind.insert(QLatin1String("onexit"),      OnExit);
        nameToKind.insert(QLatin1String("history"),     History);
        nameToKind.insert(QLatin1String("raise"),       Raise);
        nameToKind.insert(QLatin1String("if"),          If);
        nameToKind.insert(QLatin1String("elseif"),      ElseIf);
        nameToKind.insert(QLatin1String("else"),        Else);
        nameToKind.insert(QLatin1String("foreach"),     Foreach);
        nameToKind.insert(QLatin1String("log"),         Log);
        nameToKind.insert(QLatin1String("datamodel"),   DataModel);
        nameToKind.insert(QLatin1String("data"),        Data);
        nameToKind.insert(QLatin1String("assign"),      Assign);
        nameToKind.insert(QLatin1String("donedata"),    DoneData);
        nameToKind.insert(QLatin1String("content"),     Content);
        nameToKind.insert(QLatin1String("param"),       Param);
        nameToKind.insert(QLatin1String("script"),      Script);
        nameToKind.insert(QLatin1String("send"),        Send);
        nameToKind.insert(QLatin1String("cancel"),      Cancel);
        nameToKind.insert(QLatin1String("invoke"),      Invoke);
        nameToKind.insert(QLatin1String("finalize"),    Finalize);
    }
    QMap<QString, ParserState::Kind>::ConstIterator it = nameToKind.constBegin();
    const QMap<QString, ParserState::Kind>::ConstIterator itEnd = nameToKind.constEnd();
    while (it != itEnd) {
        if (it.key() == name)
            return it.value();
        ++it;
    }
    return None;
}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1046, as _ZN21QScxmlCompilerPrivate11ParserState18requiredAttributesENS0_4KindE
inline QStringList QScxmlCompilerPrivate::ParserState::requiredAttributes(QScxmlCompilerPrivate::ParserState::Kind kind)
{
    switch (kind) {
    case Scxml:      return QStringList() << QStringLiteral("version");
    case State:      return QStringList();
    case Parallel:   return QStringList();
    case Transition: return QStringList();
    case Initial:    return QStringList();
    case Final:      return QStringList();
    case OnEntry:    return QStringList();
    case OnExit:     return QStringList();
    case History:    return QStringList();
    case Raise:      return QStringList() << QStringLiteral("event");
    case If:         return QStringList() << QStringLiteral("cond");
    case ElseIf:     return QStringList() << QStringLiteral("cond");
    case Else:       return QStringList();
    case Foreach:    return QStringList() << QStringLiteral("array")
                                          << QStringLiteral("item");
    case Log:        return QStringList();
    case DataModel:  return QStringList();
    case Data:       return QStringList() << QStringLiteral("id");
    case Assign:     return QStringList() << QStringLiteral("location");
    case DoneData:   return QStringList();
    case Content:    return QStringList();
    case Param:      return QStringList() << QStringLiteral("name");
    case Script:     return QStringList();
    case Send:       return QStringList();
    case Cancel:     return QStringList();
    case Invoke:     return QStringList();
    case Finalize:   return QStringList();
    default:         return QStringList();
    }
    return QStringList();
}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1081, as _ZN21QScxmlCompilerPrivate11ParserState18optionalAttributesENS0_4KindE
inline QStringList QScxmlCompilerPrivate::ParserState::optionalAttributes(QScxmlCompilerPrivate::ParserState::Kind kind)
{
    switch (kind) {
    case Scxml:      return QStringList() << QStringLiteral("initial")
                                          << QStringLiteral("datamodel")
                                          << QStringLiteral("binding")
                                          << QStringLiteral("name");
    case State:      return QStringList() << QStringLiteral("id")
                                          << QStringLiteral("initial");
    case Parallel:   return QStringList() << QStringLiteral("id");
    case Transition: return QStringList() << QStringLiteral("event")
                                          << QStringLiteral("cond")
                                          << QStringLiteral("target")
                                          << QStringLiteral("type");
    case Initial:    return QStringList();
    case Final:      return QStringList() << QStringLiteral("id");
    case OnEntry:    return QStringList();
    case OnExit:     return QStringList();
    case History:    return QStringList() << QStringLiteral("id")
                                          << QStringLiteral("type");
    case Raise:      return QStringList();
    case If:         return QStringList();
    case ElseIf:     return QStringList();
    case Else:       return QStringList();
    case Foreach:    return QStringList() << QStringLiteral("index");
    case Log:        return QStringList() << QStringLiteral("label")
                                          << QStringLiteral("expr");
    case DataModel:  return QStringList();
    case Data:       return QStringList() << QStringLiteral("src")
                                          << QStringLiteral("expr");
    case Assign:     return QStringList() << QStringLiteral("expr");
    case DoneData:   return QStringList();
    case Content:    return QStringList() << QStringLiteral("expr");
    case Param:      return QStringList() << QStringLiteral("expr")
                                          << QStringLiteral("location");
    case Script:     return QStringList() << QStringLiteral("src");
    case Send:       return QStringList() << QStringLiteral("event")
                                          << QStringLiteral("eventexpr")
                                          << QStringLiteral("id")
                                          << QStringLiteral("idlocation")
                                          << QStringLiteral("type")
                                          << QStringLiteral("typeexpr")
                                          << QStringLiteral("namelist")
                                          << QStringLiteral("delay")
                                          << QStringLiteral("delayexpr")
                                          << QStringLiteral("target")
                                          << QStringLiteral("targetexpr");
    case Cancel:     return QStringList() << QStringLiteral("sendid")
                                          << QStringLiteral("sendidexpr");
    case Invoke:     return QStringList() << QStringLiteral("type")
                                          << QStringLiteral("typeexpr")
                                          << QStringLiteral("src")
                                          << QStringLiteral("srcexpr")
                                          << QStringLiteral("id")
                                          << QStringLiteral("idlocation")
                                          << QStringLiteral("namelist")
                                          << QStringLiteral("autoforward");
    case Finalize:   return QStringList();
    default:         return QStringList();
    }
    return QStringList();
}
//  -----------------------------------------------------------------------

//  bool QScxmlCompilerPrivate::ParserState::collectChars()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate11ParserState12collectCharsEv(
    QScxmlCompilerPrivate::ParserState *self) {
  return self->collectChars();
}

//  QScxmlCompilerPrivate::ParserState::ParserState(Kind someKind)
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::ParserState *ritual_ZN21QScxmlCompilerPrivate11ParserStateC1ENS0_4KindE(
    QScxmlCompilerPrivate::ParserState::Kind someKind) {
  return new QScxmlCompilerPrivate::ParserState(someKind);
}

//  QScxmlCompilerPrivate::ParserState::~ParserState()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate11ParserStateD1Ev(
    QScxmlCompilerPrivate::ParserState *self) {
  delete self;
}

//  bool QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind
//      child) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QScxmlCompilerPrivate11ParserState10validChildENS0_4KindE(
    const QScxmlCompilerPrivate::ParserState *self,
    QScxmlCompilerPrivate::ParserState::Kind child) {
  return self->validChild(child);
}

//  bool QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind
//      parent, ParserState::Kind child)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate11ParserState10validChildENS0_4KindES1_(
    QScxmlCompilerPrivate::ParserState::Kind parent,
    QScxmlCompilerPrivate::ParserState::Kind child) {
  return QScxmlCompilerPrivate::ParserState::validChild(parent, child);
}

//  bool
//      QScxmlCompilerPrivate::ParserState::isExecutableContent(ParserState::
//      Kind kind)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate11ParserState19isExecutableContentENS0_4KindE(
    QScxmlCompilerPrivate::ParserState::Kind kind) {
  return QScxmlCompilerPrivate::ParserState::isExecutableContent(kind);
}

//  Kind
//      QScxmlCompilerPrivate::ParserState::nameToParserStateKind(QStringView
//      name)
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::ParserState::Kind ritual_ZN21QScxmlCompilerPrivate11ParserState21nameToParserStateKindE11QStringView(
    const QString *name) {
  return QScxmlCompilerPrivate::ParserState::nameToParserStateKind(
      QStringView(*name));
}

//  QStringList QScxmlCompilerPrivate::ParserState::requiredAttributes(Kind
//      kind)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN21QScxmlCompilerPrivate11ParserState18requiredAttributesENS0_4KindE(
    QScxmlCompilerPrivate::ParserState::Kind kind) {
  return new QList<QString>(
      QScxmlCompilerPrivate::ParserState::requiredAttributes(
          kind));
}

//  QStringList QScxmlCompilerPrivate::ParserState::optionalAttributes(Kind
//      kind)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN21QScxmlCompilerPrivate11ParserState18optionalAttributesENS0_4KindE(
    QScxmlCompilerPrivate::ParserState::Kind kind) {
  return new QList<QString>(
      QScxmlCompilerPrivate::ParserState::optionalAttributes(
          kind));
}

//  reads the data member Kind QScxmlCompilerPrivate::ParserState::kind
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::ParserState::Kind ritual_get_21QScxmlCompilerPrivate11ParserState4kind(
    QScxmlCompilerPrivate::ParserState *self) {
  return self->kind;
}

//  writes the data member Kind QScxmlCompilerPrivate::ParserState::kind
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate11ParserState4kind(
    QScxmlCompilerPrivate::ParserState *self,
    QScxmlCompilerPrivate::ParserState::Kind value) {
  self->kind = value;
}

//  reads the data member QString QScxmlCompilerPrivate::ParserState::chars
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QScxmlCompilerPrivate11ParserState5chars(
    QScxmlCompilerPrivate::ParserState *self) {
  return new QString(self->chars);
}

//  writes the data member QString QScxmlCompilerPrivate::ParserState::chars
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate11ParserState5chars(
    QScxmlCompilerPrivate::ParserState *self,
    const QString *value) {
  self->chars = *value;
}

//  reads the data member DocumentModel::Instruction *
//      QScxmlCompilerPrivate::ParserState::instruction
extern "C" Q_DECL_EXPORT
DocumentModel::Instruction *ritual_get_21QScxmlCompilerPrivate11ParserState11instruction(
    QScxmlCompilerPrivate::ParserState *self) {
  return self->instruction;
}

//  writes the data member DocumentModel::Instruction *
//      QScxmlCompilerPrivate::ParserState::instruction
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate11ParserState11instruction(
    QScxmlCompilerPrivate::ParserState *self,
    DocumentModel::Instruction *value) {
  self->instruction = value;
}

//  reads the data member DocumentModel::InstructionSequence *
//      QScxmlCompilerPrivate::ParserState::instructionContainer
extern "C" Q_DECL_EXPORT
DocumentModel::InstructionSequence *ritual_get_21QScxmlCompilerPrivate11ParserState20instructionContainer(
    QScxmlCompilerPrivate::ParserState *self) {
  return self->instructionContainer;
}

//  writes the data member DocumentModel::InstructionSequence *
//      QScxmlCompilerPrivate::ParserState::instructionContainer
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate11ParserState20instructionContainer(
    QScxmlCompilerPrivate::ParserState *self,
    DocumentModel::InstructionSequence *value) {
  self->instructionContainer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QScxmlCompilerPrivate::ParserState>::QList()
extern "C" Q_DECL_EXPORT
QList<QScxmlCompilerPrivate::ParserState> *ritual_list_make_QScxmlCompilerPrivate__ParserState() {
  return new QList<QScxmlCompilerPrivate::ParserState>();
}

//  void QList<QScxmlCompilerPrivate::ParserState>::append(const
//      QScxmlCompilerPrivate::ParserState &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScxmlCompilerPrivate__ParserState(
    QList<QScxmlCompilerPrivate::ParserState> *self,
    const QScxmlCompilerPrivate::ParserState *element) {
  self->append(*element);
}

//  qsizetype QList<QScxmlCompilerPrivate::ParserState>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScxmlCompilerPrivate__ParserState(
    const QList<QScxmlCompilerPrivate::ParserState> *self) {
  return self->size();
}

//  const QScxmlCompilerPrivate::ParserState
//      &QList<QScxmlCompilerPrivate::ParserState>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::ParserState *ritual_list_at_QScxmlCompilerPrivate__ParserState(
    const QList<QScxmlCompilerPrivate::ParserState> *self,
    long long index) {
  return new QScxmlCompilerPrivate::ParserState(self->at(index));
}

//  QList<QScxmlCompilerPrivate::ParserState>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScxmlCompilerPrivate__ParserState(
    QList<QScxmlCompilerPrivate::ParserState> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlCompilerPrivate::ParserState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlCompilerPrivate_ParserState() {
  return new QMetaType(QMetaType::fromType<QScxmlCompilerPrivate::ParserState>());
}

//  the QMetaType of QList<QScxmlCompilerPrivate::ParserState>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScxmlCompilerPrivate__ParserState() {
  return new QMetaType(QMetaType::fromType<QList<QScxmlCompilerPrivate::ParserState>>());
}

//  the QMetaSequence of QList<QScxmlCompilerPrivate::ParserState>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScxmlCompilerPrivate__ParserState() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScxmlCompilerPrivate::ParserState>>());
}
