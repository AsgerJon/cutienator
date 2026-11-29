//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontrolflow_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4compilercontrolflow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QV4::Compiler::ControlFlowCatch that Python can take functions over in. Every QV4::Compiler::ControlFlowCatch
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQV4_Compiler_ControlFlowCatchCall0)(const void *, int *);
typedef void * (*CuteQV4_Compiler_ControlFlowCatchCall1)(const void *, int *);
typedef QString * (*CuteQV4_Compiler_ControlFlowCatchCall2)(const void *, int *);
class CuteQV4_Compiler_ControlFlowCatch : public QV4::Compiler::ControlFlowCatch {
public:
  using QV4::Compiler::ControlFlowCatch::ControlFlowCatch;
  CuteQV4_Compiler_ControlFlowCatch(const QV4::Compiler::ControlFlowCatch & other) : QV4::Compiler::ControlFlowCatch(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN3QV48Compiler11ControlFlow14requiresUnwindEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV48Compiler11ControlFlow13unwindHandlerEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK3QV48Compiler11ControlFlow5labelEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  bool QV4::Compiler::ControlFlowCatch::requiresUnwind()
  bool requiresUnwind() override {
    if (taken[0]) {
      int handled = 0;
      CuteQV4_Compiler_ControlFlowCatchCall0 call = reinterpret_cast<CuteQV4_Compiler_ControlFlowCatchCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QV4::Compiler::ControlFlowCatch::requiresUnwind();
  }

  //  BytecodeGenerator::ExceptionHandler
  //      *QV4::Compiler::ControlFlowCatch::unwindHandler()
  BytecodeGenerator::ExceptionHandler *unwindHandler() override {
    if (taken[1]) {
      int handled = 0;
      CuteQV4_Compiler_ControlFlowCatchCall1 call = reinterpret_cast<CuteQV4_Compiler_ControlFlowCatchCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<BytecodeGenerator::ExceptionHandler *>(given);
    }
    return QV4::Compiler::ControlFlowCatch::unwindHandler();
  }

  //  QString QV4::Compiler::ControlFlow::label() const
  QString label() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQV4_Compiler_ControlFlowCatchCall2 call = reinterpret_cast<CuteQV4_Compiler_ControlFlowCatchCall2>(taken[2]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QV4::Compiler::ControlFlow::label();
  }
};

//  bool QV4::Compiler::ControlFlowCatch::requiresUnwind()
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV48Compiler16ControlFlowCatch14requiresUnwindEv(
    QV4::Compiler::ControlFlowCatch *self) {
  return self->requiresUnwind();
}

//  QV4::Compiler::ControlFlowCatch::~ControlFlowCatch()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler16ControlFlowCatchD1Ev(
    QV4::Compiler::ControlFlowCatch *self) {
  delete self;
}

//  a Python function taken by a CuteQV4_Compiler_ControlFlowCatch, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QV4_Compiler_ControlFlowCatch(
    QV4::Compiler::ControlFlowCatch *self,
    const char *key,
    void *call) {
  return static_cast<CuteQV4_Compiler_ControlFlowCatch *>(self)->take(key, call);
}

//  bool QV4::Compiler::ControlFlowCatch::requiresUnwind()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN3QV48Compiler16ControlFlowCatch14requiresUnwindEv(
    QV4::Compiler::ControlFlowCatch *self) {
  return self->QV4::Compiler::ControlFlowCatch::requiresUnwind();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlJS::AST::Catch *
//      QV4::Compiler::ControlFlowCatch::catchExpression
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Catch *ritual_get_3QV48Compiler16ControlFlowCatch15catchExpression(
    QV4::Compiler::ControlFlowCatch *self) {
  return self->catchExpression;
}

//  writes the data member QQmlJS::AST::Catch *
//      QV4::Compiler::ControlFlowCatch::catchExpression
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler16ControlFlowCatch15catchExpression(
    QV4::Compiler::ControlFlowCatch *self,
    QQmlJS::AST::Catch *value) {
  self->catchExpression = value;
}

//  reads the data member bool QV4::Compiler::ControlFlowCatch::insideCatch
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler16ControlFlowCatch11insideCatch(
    QV4::Compiler::ControlFlowCatch *self) {
  return self->insideCatch;
}

//  writes the data member bool QV4::Compiler::ControlFlowCatch::insideCatch
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler16ControlFlowCatch11insideCatch(
    QV4::Compiler::ControlFlowCatch *self,
    bool value) {
  self->insideCatch = value;
}
