//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qlogging.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_set_18QMessageLogContext4file,
//  ritual_set_18QMessageLogContext8function and
//  ritual_set_18QMessageLogContext8category, rewritten by hand on 2026-12-12
//  and kept by hand; see bin/dev_tooling/by_hand.txt. The member keeps the
//  address of the letters it is given, and Python frees the letters it hands
//  over when the call returns: each of these rituals gives the member a copy
//  that lives as long as the program, as FieldExpert now writes it.
#include <QtCore/qglobal.h>
#include <QtCore/qmetatype.h>

//  QMessageLogContext::QMessageLogContext()
extern "C" Q_DECL_EXPORT
QMessageLogContext *ritual_ZN18QMessageLogContextC1Ev() {
  return new QMessageLogContext();
}

//  QMessageLogContext::QMessageLogContext(const char *fileName, int
//      lineNumber, const char *functionName, const char *categoryName)
extern "C" Q_DECL_EXPORT
QMessageLogContext *ritual_ZN18QMessageLogContextC1EPKciS1_S1_(
    const char *fileName,
    int lineNumber,
    const char *functionName,
    const char *categoryName) {
  return new QMessageLogContext(
      fileName,
      lineNumber,
      functionName,
      categoryName);
}

//  reads the data member int QMessageLogContext::version
extern "C" Q_DECL_EXPORT
int ritual_get_18QMessageLogContext7version(QMessageLogContext *self) {
  return self->version;
}

//  writes the data member int QMessageLogContext::version
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext7version(
    QMessageLogContext *self,
    int value) {
  self->version = value;
}

//  reads the data member int QMessageLogContext::line
extern "C" Q_DECL_EXPORT
int ritual_get_18QMessageLogContext4line(QMessageLogContext *self) {
  return self->line;
}

//  writes the data member int QMessageLogContext::line
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext4line(
    QMessageLogContext *self,
    int value) {
  self->line = value;
}

//  reads the data member const char * QMessageLogContext::file
extern "C" Q_DECL_EXPORT
const char *ritual_get_18QMessageLogContext4file(QMessageLogContext *self) {
  return self->file;
}

//  writes the data member const char * QMessageLogContext::file
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext4file(
    QMessageLogContext *self,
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
  self->file = kept;
}

//  reads the data member const char * QMessageLogContext::function
extern "C" Q_DECL_EXPORT
const char *ritual_get_18QMessageLogContext8function(
    QMessageLogContext *self) {
  return self->function;
}

//  writes the data member const char * QMessageLogContext::function
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext8function(
    QMessageLogContext *self,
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
  self->function = kept;
}

//  reads the data member const char * QMessageLogContext::category
extern "C" Q_DECL_EXPORT
const char *ritual_get_18QMessageLogContext8category(
    QMessageLogContext *self) {
  return self->category;
}

//  writes the data member const char * QMessageLogContext::category
extern "C" Q_DECL_EXPORT
void ritual_set_18QMessageLogContext8category(
    QMessageLogContext *self,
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
  self->category = kept;
}

//  the QMetaType of QMessageLogContext, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMessageLogContext() {
  return new QMetaType(QMetaType::fromType<QMessageLogContext>());
}
