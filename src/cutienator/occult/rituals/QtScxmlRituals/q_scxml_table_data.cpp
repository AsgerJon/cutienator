//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmltabledata.h, Qt 6.12.0. Edited by hand on 2026-11-25: added
//  by hand, rituals for functions the generator leaves out: 2. Edited by
//  hand on 2026-12-12: instructions and dataNames of CuteQScxmlTableData,
//  with their typedefs CuteQScxmlTableDataCall8 and CuteQScxmlTableDataCall9
//  and their places in take, and the constructor
//  ritual_ZN15QScxmlTableDataC1Ev, as the Cute++ class now fills in every
//  function Qt leaves open. Kept as it is when the generator runs again.
#include <QtScxml/qscxmltabledata.h>
#include <QtCore/qstring.h>
#include <QtScxml/qscxmlexecutablecontent.h>
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#include <QtScxml/private/qscxmltabledata_p.h>
#include <cstring>

//  A QScxmlTableData that Python can take functions over in. Every QScxmlTableData
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQScxmlTableDataCall0)(const void *, QScxmlExecutableContent::StringId, int *);
typedef const QScxmlExecutableContent::EvaluatorInfo * (*CuteQScxmlTableDataCall1)(const void *, QScxmlExecutableContent::EvaluatorId, int *);
typedef const QScxmlExecutableContent::AssignmentInfo * (*CuteQScxmlTableDataCall2)(const void *, QScxmlExecutableContent::EvaluatorId, int *);
typedef const QScxmlExecutableContent::ForeachInfo * (*CuteQScxmlTableDataCall3)(const void *, QScxmlExecutableContent::EvaluatorId, int *);
typedef QScxmlExecutableContent::ContainerId (*CuteQScxmlTableDataCall4)(const void *, int *);
typedef QString * (*CuteQScxmlTableDataCall5)(const void *, int *);
typedef void * (*CuteQScxmlTableDataCall6)(const void *, int *);
typedef void * (*CuteQScxmlTableDataCall7)(const void *, int, int *);
//  Written by hand on 2026-12-12: instructions gives Qt the address of the
//  instructions Python keeps, dataNames as well, and the count of its
//  string ids through the place Qt hands; see 'CuteMixin._writeReferences'.
typedef void * (*CuteQScxmlTableDataCall8)(const void *, int *);
typedef void * (*CuteQScxmlTableDataCall9)(const void *, int *, int *);
class CuteQScxmlTableData : public QScxmlTableData {
public:
  using QScxmlTableData::QScxmlTableData;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK15QScxmlTableData6stringEi")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData13evaluatorInfoEi")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData14assignmentInfoEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData11foreachInfoEi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData12initialSetupEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData4nameEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData17stateMachineTableEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData14serviceFactoryEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData12instructionsEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlTableData9dataNamesEPi")) {
      taken[9] = call;
      return true;
    }
    return false;
  }

  //  QString QScxmlTableData::string(QScxmlExecutableContent::StringId id)
  //      const
  QString string(QScxmlExecutableContent::StringId id) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQScxmlTableDataCall0 call = reinterpret_cast<CuteQScxmlTableDataCall0>(taken[0]);
      QString * given = call(this, id, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }

  //  QScxmlExecutableContent::EvaluatorInfo
  //      QScxmlTableData::evaluatorInfo(QScxmlExecutableContent::Evaluator
  //      Id evaluatorId) const
  QScxmlExecutableContent::EvaluatorInfo evaluatorInfo(
      QScxmlExecutableContent::EvaluatorId evaluatorId) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQScxmlTableDataCall1 call = reinterpret_cast<CuteQScxmlTableDataCall1>(taken[1]);
      const QScxmlExecutableContent::EvaluatorInfo * given = call(this, evaluatorId, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QScxmlExecutableContent::AssignmentInfo
  //      QScxmlTableData::assignmentInfo(QScxmlExecutableContent::Evaluato
  //      rId assignmentId) const
  QScxmlExecutableContent::AssignmentInfo assignmentInfo(
      QScxmlExecutableContent::EvaluatorId assignmentId) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQScxmlTableDataCall2 call = reinterpret_cast<CuteQScxmlTableDataCall2>(taken[2]);
      const QScxmlExecutableContent::AssignmentInfo * given = call(this, assignmentId, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QScxmlExecutableContent::ForeachInfo
  //      QScxmlTableData::foreachInfo(QScxmlExecutableContent::EvaluatorId
  //      foreachId) const
  QScxmlExecutableContent::ForeachInfo foreachInfo(
      QScxmlExecutableContent::EvaluatorId foreachId) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQScxmlTableDataCall3 call = reinterpret_cast<CuteQScxmlTableDataCall3>(taken[3]);
      const QScxmlExecutableContent::ForeachInfo * given = call(this, foreachId, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  QScxmlExecutableContent::ContainerId QScxmlTableData::initialSetup()
  //      const
  QScxmlExecutableContent::ContainerId initialSetup() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQScxmlTableDataCall4 call = reinterpret_cast<CuteQScxmlTableDataCall4>(taken[4]);
      QScxmlExecutableContent::ContainerId given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  QString QScxmlTableData::name() const
  QString name() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQScxmlTableDataCall5 call = reinterpret_cast<CuteQScxmlTableDataCall5>(taken[5]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }

  //  const qint32 *QScxmlTableData::stateMachineTable() const
  const qint32 *stateMachineTable() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQScxmlTableDataCall6 call = reinterpret_cast<CuteQScxmlTableDataCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<const qint32 *>(given);
    }
    return {};
  }

  //  QScxmlInvokableServiceFactory *QScxmlTableData::serviceFactory(int
  //      id) const
  QScxmlInvokableServiceFactory *serviceFactory(int id) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQScxmlTableDataCall7 call = reinterpret_cast<CuteQScxmlTableDataCall7>(taken[7]);
      void * given = call(this, id, &handled);
      if (handled) return static_cast<QScxmlInvokableServiceFactory *>(given);
    }
    return {};
  }

  //  QScxmlExecutableContent::InstructionId *QScxmlTableData::instructions()
  //      const
  //  Written by hand on 2026-12-12. Qt has no function of its own here:
  //  without an answer from Python, no instructions, a null address.
  QScxmlExecutableContent::InstructionId *instructions() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQScxmlTableDataCall8 call = reinterpret_cast<CuteQScxmlTableDataCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QScxmlExecutableContent::InstructionId *>(given);
    }
    return nullptr;
  }

  //  QScxmlExecutableContent::StringId *QScxmlTableData::dataNames(int
  //      *count) const
  //  Written by hand on 2026-12-12. Python writes the count where Qt
  //  says, as the table data Qt generates does. Qt has no function of its
  //  own here: without an answer from Python, no data names, a null address
  //  and a count of 0.
  QScxmlExecutableContent::StringId *dataNames(int *count) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQScxmlTableDataCall9 call = reinterpret_cast<CuteQScxmlTableDataCall9>(taken[9]);
      void * given = call(this, count, &handled);
      if (handled) return static_cast<QScxmlExecutableContent::StringId *>(given);
    }
    if (count) *count = 0;
    return nullptr;
  }
};

//  QScxmlTableData::QScxmlTableData(), the constructor C++ writes itself
//  Written by hand on 2026-12-12: the Cute++ class fills in every function
//  Qt leaves open, so one is made, for a class of Python built on
//  QScxmlTableData.
extern "C" Q_DECL_EXPORT
QScxmlTableData *ritual_ZN15QScxmlTableDataC1Ev() {
  return new CuteQScxmlTableData();
}

//  QScxmlTableData::~QScxmlTableData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlTableDataD1Ev(QScxmlTableData *self) {
  delete self;
}

//  QString QScxmlTableData::string(QScxmlExecutableContent::StringId id)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QScxmlTableData6stringEi(
    const QScxmlTableData *self,
    QScxmlExecutableContent::StringId id) {
  return new QString(self->string(id));
}

//  QScxmlExecutableContent::EvaluatorInfo
//      QScxmlTableData::evaluatorInfo(QScxmlExecutableContent::EvaluatorId
//      evaluatorId) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorInfo *ritual_ZNK15QScxmlTableData13evaluatorInfoEi(
    const QScxmlTableData *self,
    QScxmlExecutableContent::EvaluatorId evaluatorId) {
  return new QScxmlExecutableContent::EvaluatorInfo(
      self->evaluatorInfo(
          evaluatorId));
}

//  QScxmlExecutableContent::AssignmentInfo
//      QScxmlTableData::assignmentInfo(QScxmlExecutableContent::EvaluatorId
//      assignmentId) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::AssignmentInfo *ritual_ZNK15QScxmlTableData14assignmentInfoEi(
    const QScxmlTableData *self,
    QScxmlExecutableContent::EvaluatorId assignmentId) {
  return new QScxmlExecutableContent::AssignmentInfo(
      self->assignmentInfo(
          assignmentId));
}

//  QScxmlExecutableContent::ForeachInfo
//      QScxmlTableData::foreachInfo(QScxmlExecutableContent::EvaluatorId
//      foreachId) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ForeachInfo *ritual_ZNK15QScxmlTableData11foreachInfoEi(
    const QScxmlTableData *self,
    QScxmlExecutableContent::EvaluatorId foreachId) {
  return new QScxmlExecutableContent::ForeachInfo(
      self->foreachInfo(
          foreachId));
}

//  QScxmlExecutableContent::ContainerId QScxmlTableData::initialSetup()
//      const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ContainerId ritual_ZNK15QScxmlTableData12initialSetupEv(
    const QScxmlTableData *self) {
  return self->initialSetup();
}

//  QString QScxmlTableData::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QScxmlTableData4nameEv(const QScxmlTableData *self) {
  return new QString(self->name());
}

//  const qint32 *QScxmlTableData::stateMachineTable() const
extern "C" Q_DECL_EXPORT
const qint32 *ritual_ZNK15QScxmlTableData17stateMachineTableEv(
    const QScxmlTableData *self) {
  return self->stateMachineTable();
}

//  QScxmlInvokableServiceFactory *QScxmlTableData::serviceFactory(int id)
//      const
extern "C" Q_DECL_EXPORT
QScxmlInvokableServiceFactory *ritual_ZNK15QScxmlTableData14serviceFactoryEi(
    const QScxmlTableData *self,
    int id) {
  return self->serviceFactory(id);
}

//  a Python function taken by a CuteQScxmlTableData, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlTableData(
    QScxmlTableData *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlTableData *>(self)->take(key, call);
}

//  QScxmlExecutableContent::InstructionId *QScxmlTableData::instructions()
//      const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InstructionId *ritual_ZNK15QScxmlTableData12instructionsEv(
    const QScxmlTableData *self) {
  return self->instructions();
}

//  QScxmlExecutableContent::StringId *QScxmlTableData::dataNames(int *count)
//      const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId *ritual_ZNK15QScxmlTableData9dataNamesEPi(
    const QScxmlTableData *self,
    int *count) {
  return self->dataNames(count);
}

//  Written by hand on 2026-12-23 (the ledger's P247), for
//  QScxmlTableData._needKnown: how many strings (0), evaluators (1),
//  assignments (2), loops (3) or services (4) a table Qt made of a document
//  has, as Qt reads there without a look; -1 for one of any other class of
//  C++, which does not say.
extern "C" Q_DECL_EXPORT
int ritual_cute_table_count(const QScxmlTableData *self, int what) {
  if (what == 4) {
    const qint32 *table = self->stateMachineTable();
    return table ? reinterpret_cast<const QScxmlExecutableContent::StateTable
                                        *>(table)->maxServiceId + 1
                 : 0;
  }
  const auto *made =
      dynamic_cast<const QScxmlInternal::GeneratedTableData *>(self);
  if (!made)
    return -1;
  switch (what) {
  case 0:
    return int(made->theStrings.size());
  case 1:
    return int(made->theEvaluators.size());
  case 2:
    return int(made->theAssignments.size());
  case 3:
    return int(made->theForeaches.size());
  }
  return -1;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlTableData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlTableData() {
  return new QMetaType(QMetaType::fromType<QScxmlTableData>());
}
