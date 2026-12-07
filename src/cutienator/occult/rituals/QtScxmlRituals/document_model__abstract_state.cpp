//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A DocumentModel::AbstractState that Python can take functions over in. Every DocumentModel::AbstractState
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteDocumentModel_AbstractStateCall0)(const void *, int *);
typedef void (*CuteDocumentModel_AbstractStateCall1)(const void *, DocumentModel::StateOrTransition *, int *);
typedef void * (*CuteDocumentModel_AbstractStateCall2)(const void *, int *);
typedef void * (*CuteDocumentModel_AbstractStateCall3)(const void *, int *);
class CuteDocumentModel_AbstractState : public DocumentModel::AbstractState {
public:
  using DocumentModel::AbstractState::AbstractState;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13DocumentModel14StateContainer15asAbstractStateEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel14StateContainer3addEPNS_17StateOrTransitionE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel14StateContainer7asStateEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel14StateContainer7asScxmlEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  AbstractState *DocumentModel::AbstractState::asAbstractState()
  DocumentModel::AbstractState *asAbstractState() override {
    if (taken[0]) {
      int handled = 0;
      CuteDocumentModel_AbstractStateCall0 call = reinterpret_cast<CuteDocumentModel_AbstractStateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::AbstractState *>(given);
    }
    return DocumentModel::AbstractState::asAbstractState();
  }

  //  void DocumentModel::StateContainer::add(StateOrTransition *s)
  void add(DocumentModel::StateOrTransition *s) override {
    if (taken[1]) {
      int handled = 0;
      CuteDocumentModel_AbstractStateCall1 call = reinterpret_cast<CuteDocumentModel_AbstractStateCall1>(taken[1]);
      call(this, s, &handled);
      if (handled) return;
    }
  }

  //  State *DocumentModel::StateContainer::asState()
  DocumentModel::State *asState() override {
    if (taken[2]) {
      int handled = 0;
      CuteDocumentModel_AbstractStateCall2 call = reinterpret_cast<CuteDocumentModel_AbstractStateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::State *>(given);
    }
    return DocumentModel::StateContainer::asState();
  }

  //  Scxml *DocumentModel::StateContainer::asScxml()
  DocumentModel::Scxml *asScxml() override {
    if (taken[3]) {
      int handled = 0;
      CuteDocumentModel_AbstractStateCall3 call = reinterpret_cast<CuteDocumentModel_AbstractStateCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Scxml *>(given);
    }
    return DocumentModel::StateContainer::asScxml();
  }
};

//  AbstractState *DocumentModel::AbstractState::asAbstractState()
extern "C" Q_DECL_EXPORT
DocumentModel::AbstractState *ritual_ZN13DocumentModel13AbstractState15asAbstractStateEv(
    DocumentModel::AbstractState *self) {
  return self->asAbstractState();
}

//  a Python function taken by a CuteDocumentModel_AbstractState, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DocumentModel_AbstractState(
    DocumentModel::AbstractState *self,
    const char *key,
    void *call) {
  return static_cast<CuteDocumentModel_AbstractState *>(self)->take(key, call);
}

//  AbstractState *DocumentModel::AbstractState::asAbstractState()
extern "C" Q_DECL_EXPORT
DocumentModel::AbstractState *ritual_own_ZN13DocumentModel13AbstractState15asAbstractStateEv(
    DocumentModel::AbstractState *self) {
  return self->DocumentModel::AbstractState::asAbstractState();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  DocumentModel::AbstractState::AbstractState()
extern "C" Q_DECL_EXPORT
DocumentModel::AbstractState *ritual_ZN13DocumentModel13AbstractStateC1Ev() {
  return new CuteDocumentModel_AbstractState();
}

//  reads the data member QString DocumentModel::AbstractState::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel13AbstractState2id(
    DocumentModel::AbstractState *self) {
  return new QString(self->id);
}

//  writes the data member QString DocumentModel::AbstractState::id
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel13AbstractState2id(
    DocumentModel::AbstractState *self,
    const QString *value) {
  self->id = *value;
}

//  QList<DocumentModel::AbstractState *>::QList()
extern "C" Q_DECL_EXPORT
QList<DocumentModel::AbstractState *> *ritual_list_make_DocumentModel__AbstractState_ptr() {
  return new QList<DocumentModel::AbstractState *>();
}

//  void QList<DocumentModel::AbstractState *>::append(const
//      DocumentModel::AbstractState * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DocumentModel__AbstractState_ptr(
    QList<DocumentModel::AbstractState *> *self,
    DocumentModel::AbstractState *element) {
  self->append(element);
}

//  qsizetype QList<DocumentModel::AbstractState *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DocumentModel__AbstractState_ptr(
    const QList<DocumentModel::AbstractState *> *self) {
  return self->size();
}

//  const DocumentModel::AbstractState * &QList<DocumentModel::AbstractState
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DocumentModel::AbstractState *ritual_list_at_DocumentModel__AbstractState_ptr(
    const QList<DocumentModel::AbstractState *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DocumentModel::AbstractState *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DocumentModel__AbstractState_ptr(
    QList<DocumentModel::AbstractState *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DocumentModel::AbstractState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DocumentModel_AbstractState() {
  return new QMetaType(QMetaType::fromType<DocumentModel::AbstractState>());
}

//  the QMetaType of QList<DocumentModel::AbstractState *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DocumentModel__AbstractState_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DocumentModel::AbstractState *>>());
}

//  the QMetaSequence of QList<DocumentModel::AbstractState *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DocumentModel__AbstractState_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DocumentModel::AbstractState *>>());
}
