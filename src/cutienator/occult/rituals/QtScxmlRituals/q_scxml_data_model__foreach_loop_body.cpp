//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmldatamodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmldatamodel.h>
#include <cstring>

//  A QScxmlDataModel::ForeachLoopBody that Python can take functions over in. Every QScxmlDataModel::ForeachLoopBody
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQScxmlDataModel_ForeachLoopBodyCall0)(const void *, bool *, int *);
class CuteQScxmlDataModel_ForeachLoopBody : public QScxmlDataModel::ForeachLoopBody {
public:
  using QScxmlDataModel::ForeachLoopBody::ForeachLoopBody;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QScxmlDataModel15ForeachLoopBody3runEPb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QScxmlDataModel::ForeachLoopBody::run(bool *ok)
  void run(bool *ok) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQScxmlDataModel_ForeachLoopBodyCall0 cuteCall = reinterpret_cast<CuteQScxmlDataModel_ForeachLoopBodyCall0>(taken[0]);
      cuteCall(this, ok, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QScxmlDataModel::ForeachLoopBody::~ForeachLoopBody()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel15ForeachLoopBodyD1Ev(
    QScxmlDataModel::ForeachLoopBody *self) {
  delete self;
}

//  void QScxmlDataModel::ForeachLoopBody::run(bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel15ForeachLoopBody3runEPb(
    QScxmlDataModel::ForeachLoopBody *self,
    bool *ok) {
  self->run(ok);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QScxmlDataModel::ForeachLoopBody::ForeachLoopBody()
extern "C" Q_DECL_EXPORT
QScxmlDataModel::ForeachLoopBody *ritual_ZN15QScxmlDataModel15ForeachLoopBodyC1Ev() {
  return new CuteQScxmlDataModel_ForeachLoopBody();
}

//  a Python function taken by a CuteQScxmlDataModel_ForeachLoopBody, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlDataModel_ForeachLoopBody(
    QScxmlDataModel::ForeachLoopBody *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlDataModel_ForeachLoopBody *>(self)->take(key, call);
}

//  the QMetaType of QScxmlDataModel::ForeachLoopBody, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlDataModel_ForeachLoopBody() {
  return new QMetaType(QMetaType::fromType<QScxmlDataModel::ForeachLoopBody>());
}
