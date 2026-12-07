//  Written by dev_tooling.RitualGenerator from the records of
//  QtStateMachineQml/6.12.0/QtStateMachineQml/private/signaltransition_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtStateMachineQml/private/qstatemachineqmlglobals_p.h>
#include <QtStateMachineQml/QtStateMachineQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/private/signaltransition_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtStateMachineQml/private/signaltransition_p.h>
#include <QtStateMachine/QStateMachine>
#include <QtCore/QMetaProperty>
#include <QtQml/QQmlInfo>
#include <QtQml/QQmlEngine>
#include <QtQml/QQmlContext>
#include <QtQml/QQmlExpression>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qjsvalue_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qqmlcontext_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtscxml/src/statemachineqml/signaltransition.cpp, line 190, as _ZN22SignalTransitionParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE
inline void SignalTransitionParser::verifyBindings(
        const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
        const QList<const QV4::CompiledData::Binding *> &props)
{
    for (int ii = 0; ii < props.size(); ++ii) {
        const QV4::CompiledData::Binding *binding = props.at(ii);

        QString propName = compilationUnit->stringAt(binding->propertyNameIndex);

        if (propName != QLatin1String("onTriggered")) {
            error(props.at(ii), SignalTransition::tr("Cannot assign to non-existent property \"%1\"").arg(propName));
            return;
        }

        if (binding->type() != QV4::CompiledData::Binding::Type_Script) {
            error(binding, SignalTransition::tr("SignalTransition: script expected"));
            return;
        }
    }
}

//  from ../qtscxml/src/statemachineqml/signaltransition.cpp, line 211, as _ZN22SignalTransitionParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE
inline void SignalTransitionParser::applyBindings(
        QObject *object, const QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
        const QList<const QV4::CompiledData::Binding *> &bindings)
{
    SignalTransition *st = qobject_cast<SignalTransition*>(object);
    st->m_compilationUnit = compilationUnit;
    st->m_bindings = bindings;
}
//  -----------------------------------------------------------------------

//  A SignalTransitionParser that Python can take functions over in. Every SignalTransitionParser
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteSignalTransitionParserCall0)(const void *, const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
typedef void (*CuteSignalTransitionParserCall1)(const void *, QObject *, const QQmlRefPointer<QV4::ExecutableCompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
class CuteSignalTransitionParser : public SignalTransitionParser {
public:
  using SignalTransitionParser::SignalTransitionParser;
  CuteSignalTransitionParser(const SignalTransitionParser & other) : SignalTransitionParser(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlCustomParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlCustomParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void SignalTransitionParser::verifyBindings(const
  //      QQmlRefPointer<QV4::CompiledData::CompilationUnit>
  //      &compilationUnit, const QList<const QV4::CompiledData::Binding *>
  //      &props)
  void verifyBindings(
      const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &props) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteSignalTransitionParserCall0 cuteCall = reinterpret_cast<CuteSignalTransitionParserCall0>(taken[0]);
      cuteCall(this, &compilationUnit, &props, &cuteHandled);
      if (cuteHandled) return;
    }
    SignalTransitionParser::verifyBindings(compilationUnit, props);
  }

  //  void SignalTransitionParser::applyBindings(QObject *object, const
  //      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
  //      const QList<const QV4::CompiledData::Binding *> &bindings)
  void applyBindings(
      QObject *object,
      const QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
      const QList<const QV4::CompiledData::Binding *> &bindings) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteSignalTransitionParserCall1 cuteCall = reinterpret_cast<CuteSignalTransitionParserCall1>(taken[1]);
      cuteCall(this, object, &compilationUnit, &bindings, &cuteHandled);
      if (cuteHandled) return;
    }
    SignalTransitionParser::applyBindings(object, compilationUnit, bindings);
  }
};

//  void SignalTransitionParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_ZN22SignalTransitionParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    SignalTransitionParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->verifyBindings(*compilationUnit, *props);
}

//  void SignalTransitionParser::applyBindings(QObject *object, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &bindings)
extern "C" Q_DECL_EXPORT
void ritual_ZN22SignalTransitionParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE(
    SignalTransitionParser *self,
    QObject *object,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *bindings) {
  self->applyBindings(object, *compilationUnit, *bindings);
}

//  SignalTransitionParser::~SignalTransitionParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN22SignalTransitionParserD1Ev(SignalTransitionParser *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  SignalTransitionParser::SignalTransitionParser()
extern "C" Q_DECL_EXPORT
SignalTransitionParser *ritual_ZN22SignalTransitionParserC1Ev() {
  return new CuteSignalTransitionParser();
}

//  SignalTransitionParser::SignalTransitionParser(const
//      SignalTransitionParser &other)
extern "C" Q_DECL_EXPORT
SignalTransitionParser *ritual_ZN22SignalTransitionParserC1ERKS_(
    const SignalTransitionParser *other) {
  return new CuteSignalTransitionParser(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  void SignalTransitionParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &props)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22SignalTransitionParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    SignalTransitionParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *props) {
  self->SignalTransitionParser::verifyBindings(*compilationUnit, *props);
}

//  void SignalTransitionParser::applyBindings(QObject *object, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QList<const QV4::CompiledData::Binding *> &bindings)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22SignalTransitionParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE(
    SignalTransitionParser *self,
    QObject *object,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QList<const QV4::CompiledData::Binding *> *bindings) {
  self->SignalTransitionParser::applyBindings(
      object,
      *compilationUnit,
      *bindings);
}

//  a Python function taken by a CuteSignalTransitionParser, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_SignalTransitionParser(
    SignalTransitionParser *self,
    const char *key,
    void *call) {
  return static_cast<CuteSignalTransitionParser *>(self)->take(key, call);
}

//  the QMetaType of SignalTransitionParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_SignalTransitionParser() {
  return new QMetaType(QMetaType::fromType<SignalTransitionParser>());
}
