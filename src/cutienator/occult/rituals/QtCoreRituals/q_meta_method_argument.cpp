//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_set_19QMetaMethodArgument4name, rewritten by hand on 2026-12-12
//  and kept by hand; see bin/dev_tooling/by_hand.txt. The member keeps the
//  address of the letters it is given, and Python frees the letters it hands
//  over when the call returns: this ritual gives the member a copy that
//  lives as long as the program, as FieldExpert now writes it.
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetatype.h>

//  QMetaMethodArgument::QMetaMethodArgument()
extern "C" Q_DECL_EXPORT
QMetaMethodArgument *ritual_ZN19QMetaMethodArgumentC1Ev() {
  return new QMetaMethodArgument();
}

//  QMetaMethodArgument::QMetaMethodArgument(const QMetaMethodArgument
//      &other)
extern "C" Q_DECL_EXPORT
QMetaMethodArgument *ritual_ZN19QMetaMethodArgumentC1ERKS_(
    const QMetaMethodArgument *other) {
  return new QMetaMethodArgument(*other);
}

//  QMetaMethodArgument::~QMetaMethodArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMetaMethodArgumentD1Ev(QMetaMethodArgument *self) {
  delete self;
}

//  reads the data member const char * QMetaMethodArgument::name
extern "C" Q_DECL_EXPORT
const char *ritual_get_19QMetaMethodArgument4name(
    QMetaMethodArgument *self) {
  return self->name;
}

//  writes the data member const char * QMetaMethodArgument::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetaMethodArgument4name(
    QMetaMethodArgument *self,
    const char *value) {
  //  The letters Python hands over live for this call alone,
  //  and the member keeps their address: it is given a copy
  //  that lives as long as the program, one for each text.
  struct Kept {
    const char *text;
    Kept *next;
  };
  static QAtomicPointer<Kept> keptFirst;
  const char *letters = value;
  const char *kept = nullptr;
  if (letters != nullptr) {
    Kept *head = keptFirst.loadAcquire();
    for (Kept *one = head; one != nullptr && kept == nullptr;
         one = one->next) {
      const char *given = letters;
      const char *known = one->text;
      while (*given != '\0' && *given == *known) {
        ++given;
        ++known;
      }
      if (*given == *known)
        kept = one->text;
    }
    if (kept == nullptr) {
      qsizetype size = 0;
      while (letters[size] != '\0')
        ++size;
      char *copy = new char[size + 1];
      for (qsizetype index = 0; index <= size; ++index)
        copy[index] = letters[index];
      Kept *made = new Kept{copy, head};
      while (!keptFirst.testAndSetOrdered(head, made)) {
        head = keptFirst.loadAcquire();
        made->next = head;
      }
      kept = copy;
    }
  }
  self->name = kept;
}

//  reads the data member const void * QMetaMethodArgument::data
extern "C" Q_DECL_EXPORT
const void *ritual_get_19QMetaMethodArgument4data(
    QMetaMethodArgument *self) {
  return self->data;
}

//  writes the data member const void * QMetaMethodArgument::data
extern "C" Q_DECL_EXPORT
void ritual_set_19QMetaMethodArgument4data(
    QMetaMethodArgument *self,
    const void *value) {
  self->data = value;
}

//  the QMetaType of QMetaMethodArgument, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaMethodArgument() {
  return new QMetaType(QMetaType::fromType<QMetaMethodArgument>());
}
