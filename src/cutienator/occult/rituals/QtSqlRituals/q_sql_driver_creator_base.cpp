//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/qsqldatabase.h, Qt 6.12.0. Changes made here are lost.
#include <QtSql/qsqldatabase.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QSqlDriverCreatorBase that Python can take functions over in. Every QSqlDriverCreatorBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQSqlDriverCreatorBaseCall0)(const void *, int *);
class CuteQSqlDriverCreatorBase : public QSqlDriverCreatorBase {
public:
  using QSqlDriverCreatorBase::QSqlDriverCreatorBase;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QSqlDriverCreatorBase12createObjectEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QSqlDriver *QSqlDriverCreatorBase::createObject() const
  QSqlDriver *createObject() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSqlDriverCreatorBaseCall0 cuteCall = reinterpret_cast<CuteQSqlDriverCreatorBaseCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSqlDriver *>(cuteGiven);
    }
    return nullptr;
  }
};

//  QSqlDriverCreatorBase::~QSqlDriverCreatorBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSqlDriverCreatorBaseD1Ev(QSqlDriverCreatorBase *self) {
  delete self;
}

//  QSqlDriver *QSqlDriverCreatorBase::createObject() const
extern "C" Q_DECL_EXPORT
QSqlDriver *ritual_ZNK21QSqlDriverCreatorBase12createObjectEv(
    const QSqlDriverCreatorBase *self) {
  return self->createObject();
}

//  QSqlDriverCreatorBase::QSqlDriverCreatorBase()
extern "C" Q_DECL_EXPORT
QSqlDriverCreatorBase *ritual_ZN21QSqlDriverCreatorBaseC1Ev() {
  return new CuteQSqlDriverCreatorBase();
}

//  a Python function taken by a CuteQSqlDriverCreatorBase, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSqlDriverCreatorBase(
    QSqlDriverCreatorBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSqlDriverCreatorBase *>(self)->take(key, call);
}

//  the QMetaType of QSqlDriverCreatorBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSqlDriverCreatorBase() {
  return new QMetaType(QMetaType::fromType<QSqlDriverCreatorBase>());
}
