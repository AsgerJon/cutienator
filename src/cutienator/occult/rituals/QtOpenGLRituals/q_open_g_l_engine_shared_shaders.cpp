//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglengineshadermanager_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-25: took out snippetNameStr, a function of Qt's
//  debug build that its library does not offer, and its row. Kept as it is
//  when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglengineshadermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QOpenGLEngineSharedShaders::QOpenGLEngineSharedShaders(QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders *ritual_ZN26QOpenGLEngineSharedShadersC1EP14QOpenGLContext(
    QOpenGLContext *context) {
  return new QOpenGLEngineSharedShaders(context);
}

//  QOpenGLEngineSharedShaders::~QOpenGLEngineSharedShaders()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOpenGLEngineSharedShadersD1Ev(
    QOpenGLEngineSharedShaders *self) {
  delete self;
}

//  QOpenGLShaderProgram *QOpenGLEngineSharedShaders::simpleProgram()
extern "C" Q_DECL_EXPORT
QOpenGLShaderProgram *ritual_ZN26QOpenGLEngineSharedShaders13simpleProgramEv(
    QOpenGLEngineSharedShaders *self) {
  return self->simpleProgram();
}

//  QOpenGLShaderProgram *QOpenGLEngineSharedShaders::blitProgram()
extern "C" Q_DECL_EXPORT
QOpenGLShaderProgram *ritual_ZN26QOpenGLEngineSharedShaders11blitProgramEv(
    QOpenGLEngineSharedShaders *self) {
  return self->blitProgram();
}

//  QOpenGLEngineShaderProg
//      *QOpenGLEngineSharedShaders::findProgramInCache(const
//      QOpenGLEngineShaderProg &prog)
extern "C" Q_DECL_EXPORT
QOpenGLEngineShaderProg *ritual_ZN26QOpenGLEngineSharedShaders18findProgramInCacheERK23QOpenGLEngineShaderProg(
    QOpenGLEngineSharedShaders *self,
    const QOpenGLEngineShaderProg *prog) {
  return self->findProgramInCache(*prog);
}

//  QOpenGLEngineSharedShaders
//      *QOpenGLEngineSharedShaders::shadersForContext(QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
QOpenGLEngineSharedShaders *ritual_ZN26QOpenGLEngineSharedShaders17shadersForContextEP14QOpenGLContext(
    QOpenGLContext *context) {
  return QOpenGLEngineSharedShaders::shadersForContext(context);
}

//  void
//      QOpenGLEngineSharedShaders::cleanupCustomStage(QOpenGLCustomShaderSta
//      ge *stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QOpenGLEngineSharedShaders18cleanupCustomStageEP24QOpenGLCustomShaderStage(
    QOpenGLEngineSharedShaders *self,
    QOpenGLCustomShaderStage *stage) {
  self->cleanupCustomStage(stage);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QOpenGLShaderProgram *
//      QOpenGLEngineSharedShaders::blitShaderProg
extern "C" Q_DECL_EXPORT
QOpenGLShaderProgram *ritual_get_26QOpenGLEngineSharedShaders14blitShaderProg(
    QOpenGLEngineSharedShaders *self) {
  return self->blitShaderProg;
}

//  writes the data member QOpenGLShaderProgram *
//      QOpenGLEngineSharedShaders::blitShaderProg
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLEngineSharedShaders14blitShaderProg(
    QOpenGLEngineSharedShaders *self,
    QOpenGLShaderProgram *value) {
  self->blitShaderProg = value;
}

//  reads the data member QOpenGLShaderProgram *
//      QOpenGLEngineSharedShaders::simpleShaderProg
extern "C" Q_DECL_EXPORT
QOpenGLShaderProgram *ritual_get_26QOpenGLEngineSharedShaders16simpleShaderProg(
    QOpenGLEngineSharedShaders *self) {
  return self->simpleShaderProg;
}

//  writes the data member QOpenGLShaderProgram *
//      QOpenGLEngineSharedShaders::simpleShaderProg
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLEngineSharedShaders16simpleShaderProg(
    QOpenGLEngineSharedShaders *self,
    QOpenGLShaderProgram *value) {
  self->simpleShaderProg = value;
}

//  reads the data member QList<QOpenGLEngineShaderProg *>
//      QOpenGLEngineSharedShaders::cachedPrograms
extern "C" Q_DECL_EXPORT
QList<QOpenGLEngineShaderProg *> *ritual_get_26QOpenGLEngineSharedShaders14cachedPrograms(
    QOpenGLEngineSharedShaders *self) {
  return &self->cachedPrograms;
}

//  writes the data member QList<QOpenGLEngineShaderProg *>
//      QOpenGLEngineSharedShaders::cachedPrograms
extern "C" Q_DECL_EXPORT
void ritual_set_26QOpenGLEngineSharedShaders14cachedPrograms(
    QOpenGLEngineSharedShaders *self,
    const QList<QOpenGLEngineShaderProg *> *value) {
  self->cachedPrograms = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined (QT_DEBUG)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source by hand, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/opengl/qopenglengineshadermanager.cpp, line 320, taken by
//  hand: Qt defines it in a debug build alone, as its header declares
//  it, and the rituals are compiled with QT_DEBUG (no QT_NO_DEBUG),
//  while Qt's library is a release build.
inline QByteArray QOpenGLEngineSharedShaders::snippetNameStr(SnippetName name)
{
    QMetaEnum m = staticMetaObject.enumerator(staticMetaObject.indexOfEnumerator("SnippetName"));
    return QByteArray(m.valueToKey(name));
}

//  On Windows the class is one Qt's library exports, so a call goes
//  through the import of the name, which the library does not have: the
//  same code stands behind that import here, as a function of its own.
#if defined(Q_OS_WIN) && defined(Q_CC_MSVC)
static QByteArray cuteSnippetNameStr(
    QOpenGLEngineSharedShaders::SnippetName name) {
  QMetaEnum m = QOpenGLEngineSharedShaders::staticMetaObject.enumerator(
      QOpenGLEngineSharedShaders::staticMetaObject.indexOfEnumerator(
          "SnippetName"));
  return QByteArray(m.valueToKey(name));
}
__declspec(selectany) void *cuteImportSnippetNameStr __asm__(
    "__imp_?snippetNameStr@QOpenGLEngineSharedShaders@@SA?AVQByteArray@@"
    "W4SnippetName@1@@Z") =
    reinterpret_cast<void *>(&cuteSnippetNameStr);
#endif  // defined(Q_OS_WIN) && defined(Q_CC_MSVC)

//  -----------------------------------------------------------------------

//  QByteArray QOpenGLEngineSharedShaders::snippetNameStr(SnippetName
//      snippetName)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN26QOpenGLEngineSharedShaders14snippetNameStrENS_11SnippetNameE(
    QOpenGLEngineSharedShaders::SnippetName snippetName) {
  return new QByteArray(
      QOpenGLEngineSharedShaders::snippetNameStr(
          snippetName));
}
#endif  // defined (QT_DEBUG)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLEngineSharedShaders, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLEngineSharedShaders() {
  return new QMetaType(QMetaType::fromType<QOpenGLEngineSharedShaders>());
}

//  the meta-object moc wrote for QOpenGLEngineSharedShaders, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpenGLEngineSharedShaders() {
  return &QOpenGLEngineSharedShaders::staticMetaObject;
}
